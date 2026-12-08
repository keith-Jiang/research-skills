# Citation verification protocol

## Table of contents

1. Eligibility screen: age, code, and acceptance
2. Two-step verification
3. Five-grade verdict
4. Grey zone means unused
5. Zero tolerance for invented citations

## Eligibility screen: age, code, and acceptance

Apply this screen before admitting any paper to the report. Existence alone
is not eligibility. The two age rules are cumulative.

### Date convention

- Freeze T, the search date, at the first search of the run and record it in
  Methodology and Scope. On a later refresh, recompute eligibility for the
  entire retained corpus, not only newly found papers.
- D is the earliest public release date of the same work: normally arXiv v1,
  or an earlier public version if verified. If no preprint exists, use the
  first public venue/publication record. A revision, new identifier for the
  same work, code release, or later acceptance does not reset D.
- C6 = T minus six calendar months; C12 = T minus twelve calendar months.
  Preserve the day of the month, clamping to the target month's last day if
  needed. D equal to a cutoff belongs to the newer window.
- Record the source URL for D. If only a month or year is known, retain that
  precision as an interval. If it straddles a cutoff, satisfy the older
  window's requirements or exclude the paper. Do not invent an exact day.
  Unverifiable dates cannot earn a recency exception; future-dated records
  need a verified public release on or before T.

### Cumulative inclusion table

| First public release | Code condition | Acceptance condition |
|---|---|---|
| C6 <= D <= T | Code may be absent | arXiv-only permitted |
| C12 <= D < C6 | Verified public implementation | arXiv-only permitted |
| D < C12 | Verified public implementation | Verified conference or journal acceptance |

Equivalently: eligible = (D >= C6 OR code_verified) AND
(D >= C12 OR acceptance_verified), for a verified D on or before T.

Checks: a three-month-old arXiv paper without code can pass; a nine-month-old
arXiv paper needs code; an eighteen-month-old paper needs both code and
acceptance. Acceptance never waives the code rule, and code never waives the
acceptance rule. Exactly six months old may lack code; exactly twelve months
old may remain arXiv-only but needs code.

### What counts as code

Open the repository or source archive and verify that it contains an
implementation of the paper's core method, experiments, or evaluation.
Prefer author-released code; a verifiable third-party implementation can
qualify if its correspondence is clear and it is labeled as third-party.
Record the code URL and which kind it is. A README-only placeholder,
"coming soon", a project page, weights/data without implementation, or a
closed API is not code. An unavailable/private repository is unverified.
Inspection is sufficient; do not claim reproducibility from merely finding
code, and do not execute untrusted code for this screen.

### What counts as acceptance

Verify acceptance from official conference proceedings or an accepted-paper
list, an explicit accepted decision on OpenReview, or a journal's accepted
article/publication record. Record venue, year, status, and evidence URL.
Acceptance is enough even if the event or issue is still upcoming. Submitted,
under review, an OpenReview submission page without an acceptance decision,
and a claimed target venue do not qualify. An arXiv copy is a reading URL,
not proof of acceptance. Do not impose an extra venue prestige whitelist.

### Screening record and exclusion scope

Keep an internal record for each candidate: title/ID, D and its source,
age bucket, code URL/status, acceptance venue/status/URL, inclusion decision,
and exclusion reason. Missing or uncertain required evidence means exclude
until verified, not include with a warning. Keep this record internal; the
reader-facing References entry contains only author, title, linked venue/year,
and verified code link when available or required. Do not print a per-paper
first-release or eligibility-receipt line. The compact format changes no
screening requirement.

Apply the same screen to every paper named in the framework or final report:
body, tables, paper-explanation blocks, References lists, historical tiers,
trend map, and candidate directions. Canonical, theoretical, survey, and
reader-supplied papers receive no exception. Excluded papers may guide
further discovery internally but cannot be cited, summarized, recommended,
or silently used to support a report claim.

Report aggregate exclusion reasons and coverage limitations, not a list of
rejected papers. If screening removes a line of work or its counter-evidence,
qualify the conclusion as applying to the eligible corpus. Do not turn "no
eligible work remains" into "no work exists". Quantity targets never override
eligibility; an empty eligible corpus produces a limitation notice, not a
fabricated survey.

## Two-step verification

For every candidate that passes the eligibility screen:

**Step 1: existence.** Search the full title (or a distinctive fragment plus
the first author's surname).
- Found with matching title and authors: existence passes. Record the
  resolved URL (ACL Anthology, OpenReview, proceedings page, arXiv abs
  page). The local References entry uses the verified venue/year or arXiv
  label as a link to the matching page, plus the verified code link. Retain
  any separate date or acceptance evidence in the internal screening record.
- Found but title or authors differ: flag and confirm whether it is the same
  work.
- Not found, or found with no resolvable page: grade UNVERIFIABLE; it does
  not enter the survey. Never keep it with a warning label attached.

**Step 2: claim accuracy.** Does each finding in the synthesis or paper block
match the abstract or relevant full-text section actually read? For task
setups, mechanisms, and numbers, check the supporting source passage. Metadata
alone cannot support those details. Paper blockquotes contain your summaries,
not fabricated verbatim quotations; literal quotations must be exact.

## Five-grade verdict

These grades describe citation accuracy only. Every usable entry also needs
to pass the eligibility screen above.

| Grade | Meaning | Usable after eligibility passes |
|---|---|---|
| VERIFIED | exists; quote matches | yes |
| MINOR | exists; small wording drift | yes, after correction |
| MAJOR | exists; quote misrepresents it | no, correct or delete |
| UNVERIFIABLE | existence cannot be confirmed | no |
| PAYWALL | exists; metadata insufficient for the claim | restricted to metadata-level statements |

## Grey zone means unused

An unconfirmable citation stays out. "There is probably a paper showing X"
with no retrieval hit: do not cite it. One fewer reference always beats one
invented reference.

In the report body, distinguish search misses from screening gaps using the
uniform marker, for example "[unconfirmed: no work retrieved in this
direction]" or "[coverage limited: no eligible work under the age/code/acceptance
filters]". Apply these markers to the coverage of a research question.
Keep excluded papers in the internal screening record.

## Zero tolerance for invented citations

Detection signals:

- a title that matches the point being argued suspiciously perfectly;
- an author-title-year-venue combination with zero retrieval hits;
- one author appearing many times in the list but only once in retrieval;
- a References entry whose paper or code URL does not resolve, or points to
  a different work, venue, or an implementation placeholder.

On discovering an invented citation: delete it immediately, then re-examine
every judgment that depended on it.
