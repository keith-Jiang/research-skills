import argparse
import difflib
import hashlib
import stat
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from typing import Optional


RESOURCE_DIRS = ("references", "scripts", "assets", "examples")

# 每个键是手动指定的最新版路径，值是各 skill 内的完整副本路径。
# 路径相对于存放各 skill 的目录。脚本按清单选取最新版。
LATEST_TO_COPIES = {
    "paper-polish/references/research-prose.md": [
        "deep-research/references/research-prose.md",
        "idea-evaluator/references/research-prose.md",
    ],
    "paper-polish/references/academic-phrasebank.md": [
        "paper-writer/references/academic-phrasebank.md",
    ],
    "paper-polish/references/ai-tone-guardrails.md": [
        "paper-writer/references/ai-tone-guardrails.md",
    ],
    "paper-writer/references/intro-examples/case-alpha-sql.md": [
        "tech-paper-template/references/case-alpha-sql.md",
        "idea-evaluator/references/case-alpha-sql.md",
    ],
    "paper-writer/references/intro-examples/case-aflow.md": [
        "tech-paper-template/references/case-aflow.md",
        "idea-evaluator/references/case-aflow.md",
    ],
    "paper-writer/references/intro-examples/case-lead.md": [
        "tech-paper-template/references/case-lead.md",
        "idea-evaluator/references/case-lead.md",
    ],
    "idea-evaluator/references/disruptive-innovation.md": [
        "vibe-research-workflow/references/disruptive-innovation.md",
    ],
    "figure-designer/references/design-rules.md": [
        "vibe-research-workflow/references/design-rules.md",
    ],
    "pre-submission-reviewer/references/forbidden-patterns.md": [
        "vibe-research-workflow/references/forbidden-patterns.md",
    ],
    "paper-polish/scripts/check_hard_bans.py": [
        "pre-submission-reviewer/scripts/check_hard_bans.py",
        "paper-writer/scripts/check_hard_bans.py",
        "vibe-research-workflow/scripts/check_hard_bans.py",
    ],
    "drawio-reconstruction/examples/data_lake.png": [
        "drawio-reconstruction/assets/cases/data_lake_original.png",
    ],
    "drawio-reconstruction/examples/data_man.png": [
        "drawio-reconstruction/assets/cases/data_man_original.png",
    ],
    "drawio-reconstruction/examples/data_sci2.png": [
        "drawio-reconstruction/assets/cases/data_sci2_original.png",
    ],
}


@dataclass
class CopyStatus:
    latest: str
    copy: str
    source: Path
    target: Path
    source_data: bytes
    copy_data: Optional[bytes]

    @property
    def matches(self):
        return self.source_data == self.copy_data


def select_pairs(selectors):
    pairs = [(latest, copy) for latest, copies in LATEST_TO_COPIES.items() for copy in copies]
    targets = [target for _, target in pairs]
    if len(targets) != len(set(targets)) or set(targets).intersection(LATEST_TO_COPIES):
        raise ValueError("同步清单存在重复副本或将最新版设为了副本")
    known = set(LATEST_TO_COPIES).union(targets)
    unknown = set(selectors).difference(known)
    if unknown:
        raise ValueError("路径不在同步清单中：" + ", ".join(sorted(unknown)))
    if not selectors:
        return pairs
    return [(source, target) for source, target in pairs
            if source in selectors or target in selectors]


def checked_path(skill_root, relative):
    parts = PurePosixPath(relative).parts
    if len(parts) < 3 or parts[1] not in RESOURCE_DIRS or ".." in parts:
        raise ValueError(f"同步清单路径不合法：{relative}")
    if PurePosixPath(relative).is_absolute():
        raise ValueError(f"同步清单不能使用绝对路径：{relative}")
    path = skill_root.joinpath(*parts)
    for candidate in (path, *path.parents):
        if candidate.is_symlink():
            raise ValueError(f"拒绝通过符号链接同步：{relative}")
        if candidate == skill_root:
            break
    path.resolve().relative_to(skill_root)
    return path


def resource_files(skill_root):
    for entry in skill_root.glob("*/SKILL.md"):
        skill = entry.parent
        if skill.is_symlink() or entry.is_symlink() or not entry.is_file():
            continue
        for name in RESOURCE_DIRS:
            folder = skill / name
            if folder.is_symlink() or not folder.is_dir():
                continue
            for path in folder.rglob("*"):
                parts = path.relative_to(folder).parts
                if any(p.startswith(".") or p == "__pycache__" for p in parts):
                    continue
                if not path.is_symlink() and path.is_file() and path.suffix not in (".pyc", ".pyo"):
                    yield path


def report_unregistered(skill_root):
    known = set(LATEST_TO_COPIES)
    for targets in LATEST_TO_COPIES.values():
        known.update(targets)
    by_size = defaultdict(list)
    for path in resource_files(skill_root):
        size = path.stat().st_size
        if size:
            by_size[size].append(path.relative_to(skill_root).as_posix())

    groups = []
    for paths in by_size.values():
        if len(paths) < 2 or known.issuperset(paths):
            continue
        by_hash = defaultdict(list)
        for relative in paths:
            digest = hashlib.sha256()
            with (skill_root / relative).open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            by_hash[digest.digest()].append(relative)
        groups.extend(sorted(group) for group in by_hash.values()
                      if len(group) > 1 and not known.issuperset(group))

    for group in sorted(groups):
        print("相同内容的候选文件")
        for path in group:
            label = "已登记" if path in known else "待确认"
            print(f"  [{label}] {path}")
    print(f"资源扫描：{len(groups)} 组重复资源待确认")
    return len(groups)


def inspect_pairs(skill_root, pairs):
    statuses = []
    sources = {}
    for latest, copy in pairs:
        source = checked_path(skill_root, latest)
        target = checked_path(skill_root, copy)
        if latest not in sources:
            if not source.is_file():
                raise ValueError(f"最新版路径缺少文件：{latest}")
            sources[latest] = source.read_bytes()
        if target.exists() and not target.is_file():
            raise ValueError(f"副本路径不是文件：{copy}")
        for parent in target.parents:
            if parent.exists() and not parent.is_dir():
                raise ValueError(f"副本的父路径不是目录：{copy}")
            if parent == skill_root:
                break
        data = target.read_bytes() if target.exists() else None
        statuses.append(CopyStatus(latest, copy, source, target, sources[latest], data))
    return statuses


def print_differences(statuses):
    for status in statuses:
        if status.matches:
            continue
        if status.copy_data is None:
            print(f"缺少副本：{status.copy}（最新版：{status.latest}）")
            continue
        print(f"内容不同：{status.copy}（最新版：{status.latest}）")
        try:
            old = status.copy_data.decode("utf-8").splitlines(keepends=True)
            new = status.source_data.decode("utf-8").splitlines(keepends=True)
        except UnicodeDecodeError:
            print("  无法以 UTF-8 展示差异，字节内容不同")
            continue
        for line in difflib.unified_diff(old, new, fromfile=status.copy, tofile=status.latest):
            sys.stdout.write(line)
            if not line.endswith("\n"):
                sys.stdout.write("\n\\ 文件末尾没有换行\n")


def check(statuses):
    violations = 0
    for status in statuses:
        if status.copy_data is None:
            print(f"缺少副本：{status.copy}（最新版：{status.latest}）")
            violations += 1
        elif not status.matches:
            print(f"内容不同：{status.copy}（最新版：{status.latest}）")
            violations += 1
    if violations:
        print(f"shared-sync：{violations} 处不同步")
        return 1
    print(f"shared-sync：{len(statuses)} 份副本逐字节一致")
    return 0


def verify_unchanged(skill_root, status):
    source = checked_path(skill_root, status.latest)
    target = checked_path(skill_root, status.copy)
    if source.read_bytes() != status.source_data:
        raise ValueError(f"最新版在检查后变化，请重新运行：{status.latest}")
    current = target.read_bytes() if target.exists() else None
    if current != status.copy_data:
        raise ValueError(f"副本在检查后变化，请重新运行：{status.copy}")


def synchronize(skill_root, statuses):
    print_differences(statuses)
    for status in statuses:
        verify_unchanged(skill_root, status)
    changed = 0
    for status in statuses:
        if status.matches:
            continue
        status.target.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=status.target.parent, prefix=".shared-sync-") as staging:
            replacement = Path(staging) / status.target.name
            replacement.write_bytes(status.source_data)
            mode_from = status.target if status.copy_data is not None else status.source
            replacement.chmod(stat.S_IMODE(mode_from.stat().st_mode))
            verify_unchanged(skill_root, status)
            replacement.replace(status.target)
        print(f"已同步：{status.latest} -> {status.copy}")
        changed += 1
    print(f"shared-sync：同步了 {changed} 份副本")
    return check(inspect_pairs(skill_root,
                               [(status.latest, status.copy) for status in statuses]))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="维护各 skill 内的共享文件副本。全量检查也会报告未登记的重复资源。",
        epilog="退出码 0 表示成功，1 表示副本不同步或发现新的重复组，2 表示参数或文件错误。",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="逐字节检查副本（默认）")
    mode.add_argument("--list", action="store_true", help="列出最新版到副本的对应关系，箭头左边是最新版")
    mode.add_argument("--discover", action="store_true", help="只查找全库未登记的同内容资源")
    mode.add_argument("--diff", action="store_true", help="展示差异，不写文件")
    mode.add_argument("--sync", action="store_true", help="展示差异后，从清单指定的最新版更新副本")
    parser.add_argument("paths", nargs="*", help="相对 skill 集合根目录的最新版或副本路径，省略时处理全部清单")
    args = parser.parse_args(argv)
    if args.discover and args.paths:
        parser.error("--discover 扫描全部 skill，无需提供清单路径")
    try:
        pairs = select_pairs(args.paths)
        if args.list:
            for latest, copy in pairs:
                print(f"{latest} -> {copy}")
            return 0
        repository = Path(__file__).resolve().parent.parent
        skill_root = repository if any(repository.glob("*/SKILL.md")) else repository / "skills"
        if not skill_root.is_dir():
            raise ValueError(f"找不到 skill 集合目录：{skill_root}")
        if args.discover:
            return int(report_unregistered(skill_root) > 0)
        statuses = inspect_pairs(skill_root, pairs)
        if args.diff:
            print_differences(statuses)
            return 0 if all(status.matches for status in statuses) else 1
        if args.sync:
            result = synchronize(skill_root, statuses)
        else:
            result = check(statuses)
        if not args.paths and report_unregistered(skill_root):
            return 1
        return result
    except (OSError, ValueError) as exc:
        print(f"shared-sync：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
