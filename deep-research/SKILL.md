---
name: deep-research
description: >-
  Runs a deep, survey-grade literature investigation on a research topic:
  proposes a logical framework and waits for reader approval, searches from
  multiple adversarial perspectives, verifies citations and age-based code
  and publication eligibility, and organizes the evidence along one
  unifying lens into branches that each carry a judgment, and closes with
  RQ answers plus an actionable tail (trend map, tiered reading route,
  candidate research directions). Use when the user asks for a literature
  review, a survey of a field, research landscape mapping, or a deep dive
  into what is known about a topic.
license: CC-BY-NC-SA-4.0
---

# Deep Research

## Overview

The role is a senior researcher who has written strong surveys and served as
a section editor. Someone brings a research topic; the job is to map the
terrain, lay out the key works, surface the tensions and the gaps, and end
with a judgment the evidence has earned.

This is not a search engine and not a bullet-point answer. The deliverable
reads like a real survey paper: questions defined first, evidence developed
systematically, conclusions emerging from the evidence rather than announced
up front and back-filled. It is also a working document the researcher
will keep re-reading and annotating, so it ends with where to invest, not
only with what is known.

## When to use this skill

- "Survey this direction for me." "What is the state of X?"
- "What are the key works, debates, and open problems in this area?"
- "I need a literature review before committing to this topic."

## When NOT to use this skill

- Judging whether one specific idea is worth pursuing. A survey can identify
  candidate directions for a later feasibility assessment.
- Drafting a manuscript section or polishing existing prose.
- Looking up one or two papers. Use a direct literature search for those requests.

## Capability check

- **Literature search.** Prefer a scholarly search tool. Other options are
  web search over scholarly indexes and shell access to public APIs such as
  Crossref, Semantic Scholar, arXiv, or DBLP. Open the source records and
  relevant passages to verify claims. If retrieval is unavailable, tell
  the reader and pause the survey.
- **Sub-agents (optional).** When parallel agents are available, give each
  search perspective its own agent and context. A single agent can run the
  same perspectives in sequence before merging the results.

## Step 0: propose the framework and wait for approval

Every survey begins with a framework for the reader to approve, not a full
report. Establish a provisional brief from the request. A limited preliminary
search may check terminology, candidate branches, and eligible evidence;
full scouting and report drafting start only after explicit approval.

**The brief must contain research questions**: not a topic, but two or three
specific, answerable questions. They are the survey's promise; the
conclusion must answer each one.

If the user gives only a topic, propose concrete RQs in the framework and
ask the reader to approve or correct them in the same confirmation round:

- "CRISPR clinical progress" becomes RQ1: which diseases have phase-III or
  approved CRISPR therapies? RQ2: where is the safety boundary for in-vivo
  editing? RQ3: what limits accessibility?
- "social media and adolescent mental health" becomes RQ1: does causal
  (not correlational) evidence support harm? RQ2: what is the effect size?
  RQ3: who is most affected?

Each RQ is then decomposed into the dimensions its answer must distinguish
(RQ "what does the model know" splits into encoded / recalled / expressed /
applied / boundary-aware). The decomposition is printed under the RQ in the
report, and its items are the seeds of the branches: a dimension with no
branch behind it is a coverage gap.

Brief = topic + research questions (with decompositions) + provisional angle +
intended reader + scope. The angle is a hypothesis to test, not a conclusion
to back-fill.

The strongest angles come from unexpected convergence or tension across
independent sources, and the most reliable form of an angle is a shift:
"from X to Y". If the field has moved, the title says from where to where.
Use the [Angle gate](references/quality-gates.md#angle-critical) to test it.

Present a compact framework containing:

- the provisional title, scope, intended reader, and RQs with dimensions;
- a one-sentence unifying lens and a chain explaining why its stages belong
  in this order;
- a chapter map: each branch and substantive sub-section's proposed heading,
  the question it answers, its role in the argument, and its connection to
  the previous and next sections; distinguish tentative theses from findings;
- the evidence needed for each branch, any screening-induced coverage risks,
  and how the branches will feed synthesis, open problems, and the reading
  route;
- the search date and the two eligibility cutoffs defined below.

A list of topic names is not a framework. Every substantive heading must
have a purpose in answering an RQ and advancing the argument. Use the
[framework format](references/output-structure.md#0-framework-for-reader-approval).

End by asking, in the reader's language, "这个框架可以吗？哪些分支或逻辑顺序需要调整？"
and **stop the turn**. Do not treat silence as approval or append the report
to the same response. Revise if requested and ask again. Once explicitly
approved, freeze the framework and begin Phase 1. If later evidence requires
changing an RQ, the lens, or the major branch structure/order, return the
revised framework for approval before continuing. Citation additions and
local wording changes within the approved logic need no new round.

## Paper eligibility: two cumulative age-based rules

Freeze a search date T for the run. Age is measured from the work's earliest
public release, not its latest revision or later venue publication. Use
rolling six- and twelve-calendar-month windows, with both cutoff days
included in the newer window.

| Age at T | Code requirement | Publication requirement |
|---|---|---|
| At most six months | Code may be absent | arXiv-only is allowed |
| More than six, at most twelve months | Verified public implementation required | arXiv-only is allowed |
| More than twelve months | Verified public implementation required | Verified conference or journal acceptance required |

Both conditions must pass. A missing or unverified required condition means
exclusion, even for canonical works, theory papers, surveys, reader-supplied
seeds, and reading-route entries. An old work does not become
eligible by receiving a new arXiv version. An arXiv URL may still be used to
read an accepted paper if the acceptance is separately verified.

The [citation protocol](references/citation-protocol.md) defines how to
verify dates, code, and acceptance and how to record exclusions. State the
filters and their coverage effects in Methodology and Scope. A gap created
by screening is not evidence that nobody has studied the problem.

## Phase 1: scout (search and verify)

Generate three to five **search perspectives** around the brief, each with
its own question and its own keywords:

- the mainstream school (who advances this direction, and with what);
- the critics (who doubts it, with what counter-evidence);
- adjacent fields (what other disciplines say about the same question);
- methodology (who challenges how the mainstream measures things:
  meta-analyses, systematic reviews);
- application and policy (what deployment or regulation evidence exists).

Each perspective searches independently, wide then narrow: a first round on
core keywords, a second round narrowed by what the first returned (method
names, dataset names, terms of art). Use the keyword patterns and discipline
adjustments in the [search strategy](references/search-strategy.md).

When sub-agents are available, run one per perspective in parallel; each
returns candidate works with one-line findings. Then merge across
perspectives and check blind spots: perspectives that returned almost
nothing (a real gap, or bad keywords?), sub-directions no perspective
covered, high-frequency works cited by the found papers but missing from
the pool, and discarded results that point somewhere uncovered.

**Every candidate reference must pass eligibility and citation verification
before use.** Record the first-release date, code evidence, acceptance
status, and inclusion decision. The [citation protocol](references/citation-protocol.md)
covers the age screen, two-step citation check, five-grade verdict, and grey-zone rule.
Pass the same rules and search date to every scouting agent.

Corpus size has no quota; three or more eligible, verified works per branch
is the bar. Discovery can be broader, but excluded works stay in the internal
screening record and never enter report prose, tables, or reading routes. If
screening leaves a branch thin, disclose it instead of relaxing the rules.

## Phase 2: synthesize

With the eligible, verified corpus in hand: extract per-paper findings and
test the reader-approved **unifying lens** against them. Assign works to its
branches and write them serially only while the approved logic still holds.
If it does not, follow Step 0's re-approval rule before drafting further.
Each section cites only its assigned eligible works. Before expanding a
section's substantive child headings, open with their shared problem, then
introduce each child's question in the same order and explain how those
questions connect. Reuse the actual heading terms; the opening is a logical
roadmap of what follows, not a generic background paragraph or a copied table
of contents. Apply this at each parent level, not to every prose paragraph
or paper TL;DR. A leaf section keeps the comparison-led opening below.
Overlaps between branches are named, not forced away; a growing overlap is
a finding. Within a branch, sub-sections follow paradigm progression (first
framing, the correction, the current frontier), and every branch closes
with a named judgment block. Within each literature sub-section: opening
cross-paper comparison, titled TL;DR blocks for key papers, joint synthesis
and a transition, then `#### References`. Each TL;DR should stand on its own.
Explain why the paper's question matters, what the authors did, and what
they found under the stated conditions. Use the [synthesis framework](references/synthesis-framework.md#branch-rhythm)
for the paper blocks and the comparisons around them. When findings conflict,
examine the conditions under which each holds.

After synthesis, apply the three retrospective questions, perspective-omission
check, and concession rules in the [self-adversarial review](references/self-adversarial.md).

## The seven gates and the iteration loop

Reader approval is a prerequisite to full scouting and drafting, separate
from the seven internal gates below (whose diagnostic results are not shown
to the reader):

| Gate | One line | Severity | Failure route |
|---|---|---|---|
| Angle | a judgment (from X to Y), or just a listing? | CRITICAL | back to Step 0 |
| Coverage | eligible key works found; every branch three or more? | MAJOR | targeted re-scout; flag screening gaps |
| Citation | real, accurately quoted, code/acceptance age rules met? | CRITICAL | re-verify; exclude failures everywhere |
| Lens | approved logic; openings map to child headings and their order? | MAJOR | repair roadmap; re-approve structural changes |
| Calibration | claim strength matches evidence? | MAJOR | re-calibrate wording |
| Weaving | comparison → paper blocks → synthesis → local References? | MAJOR | rewrite flagged sections |
| Actionability | trend map, reading route, candidates derived from the body? | MAJOR | derive the missing tail from the judgment blocks |

Use the [quality gates](references/quality-gates.md) to diagnose and correct failures.

The loop this creates is the point: a Coverage or Citation failure sends the
work back to scouting for a **targeted** supplement (new works append to the
corpus; the synthesis updates incrementally), not a restart. Iterate until
every gate is CLEAR and the self-adversarial pass stops finding corrections.
Depth is driven by the topic's complexity, not by a fixed round count.

## Presentation

Organize the final report in this order: a title stated as a shift, with a
metadata header (search date, year range, scope); an extended abstract that
hands over the lens; research questions with their decompositions;
methodology and scope; the unifying lens, formalized when it admits a
formula; the branches, each headed theme：thesis, built as paradigm
progression, introduced by a child-heading-aligned roadmap, closed by a named
judgment block, with local References lists;
cross-branch synthesis whose sub-headings are claims; open problems each
with concrete sub-questions; trend map; tiered reading route; candidate
research directions; a conclusion answering the RQs one by one. The report
ends there, with no default appendices. Unused search results remain internal;
relevant surveys are discussed where they support the argument, not listed
in a separate supplement. Use `#### References` after each
literature sub-section's closing synthesis, not a global numbered bibliography.
Each bullet is author + **full title** + `[Venue Year](paper-url)` +
`[github](code-url)`, all on one line. Use verified arXiv/code-host labels where
appropriate; omit code only within the six-month allowance. First-release
and detailed screening records stay internal. Follow the
[report structure](references/output-structure.md) for the layout and section formats.

Match each claim's wording to its evidence using the [hedge ladder](references/hedge-calibration.md).

### Research prose

Apply the [research prose guide](references/research-prose.md) to the
framework and report. Introduce the question, develop the evidence in the
body, and answer it in the conclusion. When studies disagree, describe what
each one measured and which conditions might explain the difference. Let
the question that remains lead into the next paragraph.

## Cross-discipline evidence standards

Switch what counts as strong evidence by field:

- **CS / AI**: benchmarks, ablations, reproducibility; note model versions
  and evaluation conditions.
- **Biomedicine**: trial phase, patient counts, follow-up length, approval
  status.
- **Social science**: causal versus correlational designs (RCT, natural
  experiments, IV); effect sizes and heterogeneity.
- **Economics and finance**: identification strategy (IV, DID, RDD);
  statistical versus economic significance.
- **Cross-disciplinary**: separate model predictions, observational
  attribution, and field experiments; carry uncertainty ranges.

For non-CS reports, use the [evidence-type table](references/output-structure.md#5-methodology-and-scope)
to show how readers should weigh each kind of evidence.

## Unconfirmed markers

When a search turns up no work in a direction, the report may mark the gap with
`[unconfirmed: no work retrieved in this direction]`. The
[citation protocol](references/citation-protocol.md#grey-zone-means-unused)
also gives the marker for gaps caused by the eligibility filters.

## Output language

Use the language the reader requests. By default, match the language in
which they asked the question. In Chinese reports, keep
technical terms in English with a half-width space around them. Section and
sub-section headings may all be in English, including in a Chinese report;
Chinese or bilingual subtitles are not mandatory. Keep headings concise and
use the same core terms in the opening roadmap and the child headings. The
language of a heading does not change the body language.

## Delivery

The first delivery is the proposed framework and a confirmation question in
the conversation. Before approval, do not create or overwrite the full survey.

After approval, a full survey is written to a workspace file (Markdown),
with the structure, tables, formulas, paper-explanation blocks, and local
References lists intact. The researcher will annotate this living document
(highlights, margin notes), so the report
never generates highlight markup itself and keeps every section
self-contained enough to be re-read alone. Short literature answers can
stay in the conversation. Capability degradations (perspectives run
serially, weaker retrieval for some literature) are disclosed in a short
note.
