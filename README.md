# research-skills
My research skills

## 维护共享文件

每个 skill 自带完整的说明、资料和脚本，复制它的目录即可带走这些文件。仓库根目录的 [维护脚本](scripts/check_shared_sync.py) 用于查看和更新复用文件。

`LATEST_TO_COPIES` 清单的键是手动指定的最新版路径，列表是各 skill 的本地副本。以清单为准。要改用另一份作为最新版，把它的路径设为键，并把原来的键移入副本列表。

```bash
python3 scripts/check_shared_sync.py --list
python3 scripts/check_shared_sync.py --check
python3 scripts/check_shared_sync.py --diff
```

`--list` 中箭头左边是最新版。需要更新副本时，显式运行 `--sync`。以下命令把写作风格的最新版复制到综述和想法评估的目录中。

```bash
python3 scripts/check_shared_sync.py --sync paper-polish/references/research-prose.md
```

全量检查还会扫描各 skill 的 `references/`、`scripts/`、`assets/` 和 `examples/`，列出内容相同且尚未登记的文件。确认需要长期同步时，把对应路径加入 `LATEST_TO_COPIES`。单独运行 `--discover` 可查看新出现的重复组。全量检查或同步后，仍有差异或待确认的重复组时，退出码为 1。
