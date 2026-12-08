# Report structure and formatting

## Table of contents

0. Framework for reader approval
1. The survey skeleton
2. Title and metadata header
3. Abstract (extended)
4. Research questions
5. Methodology and scope
6. Unifying lens
7. Branch sections
8. Cross-branch synthesis
9. Open problems
10. Trend map
11. Reading route
12. Candidate research directions
13. Conclusion
14. Citations and References lists
15. Formatting discipline
16. Length

The deliverable reads like a survey written by a researcher for a
researcher: explicit research questions, one organizing lens stated before
the detail, branches that each carry a judgment, cross-branch synthesis,
and a tail that tells the reader where to invest (trend map, reading route,
candidate directions). It is a working document that will be re-read and
annotated, so every section is built to be navigable on its own.

## 0. Framework for reader approval

The first response is a proposed framework, not the survey below. Present
its argument in compact form, using this structure in the reader's language:

```
## 拟定调研框架
**暂定标题与范围**：[topic, provisional angle, scope, intended reader]
**研究问题**：[RQ1–RQ3 and the dimensions each must distinguish]
**统一视角**：[one sentence]
**逻辑主线**：[A → B → C, explaining why each step leads to the next]

| 章节 / 核心小节 | 回答哪个问题 | 在论证中承担什么作用 | 与前后章节如何衔接 |
|---|---|---|---|
| [Branch I and its sub-sections] | [RQ/dimension] | [what it must establish] | [premise inherited / question passed forward] |
| [Branch II and its sub-sections] | [...] | [...] | [...] |

**证据需求与覆盖风险**：[what each branch needs; known screening limitations]
**收束方式**：[how branches feed synthesis → open problems → trend map / reading route / candidates]
**纳入规则**：[search date T, C6, C12; cumulative code and acceptance requirements]

这个框架可以吗？哪些分支或逻辑顺序需要调整？
```

Stop after the question and wait for explicit approval. Label proposed
theses as tentative; do not imply full verification from a preliminary
search. Any named seed paper must already pass the eligibility screen.
Bare headings such as "Methods / Applications / Challenges" without their
RQ roles and connections are not an acceptable framework. Approval covers
the logical structure, not a commitment to a particular conclusion.

## 1. The survey skeleton

Use the following full-report structure only after framework approval.
Numbering rule: all body sections are numbered consecutively (Research
Questions through Conclusion); the Abstract is unnumbered. The report ends
at Conclusion, with no default appendices. Branch count follows the lens,
not a fixed range: a narrow topic may need three branches, a field-level
survey may need twelve. Section numbers after the branches float accordingly.

Section and sub-section headings may all be in English even when the body
is Chinese. The skeleton below demonstrates that combination; it does not
require translating the body or adding Chinese glosses to each heading.
Chinese or bilingual headings remain available when requested. The structural
roles are fixed, not the exact wording: use concise, topic-specific headings
whose core terms recur in the parent opening. References stays in English.

```
# [Topic]：从"[X]"到"[Y]"

**调研时间：YYYY-MM-DD**
**覆盖重点：[year range]，尤其关注 [recent window]**
**范围：[sub-directions in scope, comma-separated]**

## Abstract
[extended abstract; structure in section 3]

## 1. Research Questions
[shared problem; introduce the RQs below in order and explain their relation]
### RQ1: [question]
[the dimensions the answer must distinguish, as bullets]
### RQ2: ... ### RQ3: ...

## 2. Methodology and Scope
[sources; search perspectives; time range; T/C6/C12; cumulative eligibility rules; screening limits]

## 3. A Unifying Lens: [lens name]
[the lens; its formalization when it admits one; why it beats the naive
 framing; the stages or layers it yields]

## 4. Branch I — [theme]: [one-line thesis or question]
[opening roadmap: shared problem → each child heading's question in order →
 why the sequence or comparison is needed; see section 7]
### 4.1 [first paradigm or stage]
[opening synthesis: compare the papers and identify their shared question]

> **[Paper A short title]**
>
> [self-contained TL;DR: motivating problem → method intuition and operation → experimental setup and main result → contribution]

> **[Paper B short title]**
>
> [a complete TL;DR of Paper B, not just its difference from Paper A; include how it was tested and what was found]

[joint conclusion, remaining limitation, and transition to the next sub-section]

#### References
- Author A et al., **[Full title A]**, [Venue Year](paper-url), [github](code-url)
- Author B et al., **[Full title B]**, [Venue Year](paper-url), [github](code-url)

### 4.2 [the correction / the current frontier]
[same rhythm: comparison → paper blocks → synthesis and transition → References]
### [named judgment block]
[branch-level judgment derived from the preceding sub-sections]

## 5. Branch II — ...

## N. Cross-Branch Synthesis: [the main question now]
[connect the questions or claims of the following sub-sections in their order]
### N.1 [a claim, as a sentence]
### N.2 ...

## N+1. Open Problems
[organize the following problems by the unresolved dependencies they share]
### OP1. [name]
[why it is open] 可研究：[three to five sub-questions]

## N+2. Trend Map: Research Directions in [year]
[one table]

## N+3. Reading Route: [reader goal]
[explain how the following tiers build on one another]
### Tier 0: [historical spine] (n papers) ... ### Tier k: ...

## N+4. Candidate Research Directions
[state the selection criterion and connect the candidate questions below]
### A. [name]   问题 / 桥接 / 优点或风险
### B. ...

## N+5. Conclusion: Answers to the Research Questions
[reconnect the RQs in their original order before answering each]
### RQ1 ... ### RQn
[optional boxed one-line programme]
```

## 2. Title and metadata header

Title = topic + angle, never topic alone. The most reliable angle form is
a shift: from where the field framed the problem to where it frames it now.

- Weak: "Large language models in medicine"
- Strong: "LLM Knowledge Research：从"模型知道什么"到"知识如何被调用、选择、更新与遗忘""
- Acceptable when no shift exists: "[Topic]: [core judgment]" ("the gap
  between general capability and clinical usability")

Metadata header: three bold lines directly under the title.

- 调研时间: the date the search was run. The document decays; a reader a
  year later must be able to see its age without asking.
- 覆盖重点: the year range covered, with the recent window called out
  ("2019–2026，尤其关注 2024–2026").
- 范围: the sub-directions in scope, comma-separated. An absence is then
  visibly a scope decision, not a search miss.

## 3. Abstract (extended)

Longer than a paper abstract, and structured. In this order and nothing
else:

1. One paragraph: how the question has changed (the problem) and what the
   survey covers.
2. The organizing choice, stated plainly ("this survey does not separate
   interpretability from deployment; it organizes by..."), followed by the
   lens in one line as a blockquote (a chain, a transition, an axis).
3. One paragraph: the single most important conceptual shift the evidence
   supports, in hedge-ladder wording.
4. A numbered list of the three to five moving centers of the field (where
   research is heading), one bolded name and one line each.
5. One closing sentence naming the next-stage question the survey points
   at.

It is not a second conclusion: no per-RQ answers, no paper citations, no
enumeration of every finding. Its job is to let the reader decide whether
to read on and to hand them the lens before the detail.

## 4. Research questions

Two or three RQs, each concrete and answerable. "How is CRISPR doing
clinically" is not an RQ; "which diseases have phase-III or approved CRISPR
therapies" is.

Each RQ is a `###` heading followed by its decomposition: the dimensions
the answer must distinguish, as bullets (RQ "what does 'know' mean" splits
into encoded / recalled / expressed / applied / boundary-aware). These
items are the seeds of the branches; a dimension with no branch or named
sub-section behind it is a coverage gap.

"Why this survey is needed" lives in the Abstract's organizing-choice
sentence. Here, open by connecting the actual RQs in their order: what each
asks and why the next follows. Do not repeat the full report outline; each
parent section supplies its own local roadmap.

## 5. Methodology and scope

Short, but the inclusion policy is always explicit. Give sources searched
(indexes, venues), search perspectives, time range, the frozen search date T,
and the actual six- and twelve-calendar-month cutoff dates C6 and C12.
Explain that age starts at the earliest public release, not a revision.

State the cumulative rules: at most six months may lack code; more than six
months requires verified public code; more than twelve months additionally
requires verified conference or journal acceptance. arXiv-only is eligible
within twelve months, subject to the code rule. Boundary days belong to the
newer window. Use the [citation protocol](citation-protocol.md) for evidence requirements.

Give the eligible corpus size and aggregate exclusion reasons. Explain any
missing historical, survey, or method coverage caused by the filters without
listing excluded papers. This is a survey of the eligible corpus, not a claim
that excluded research does not exist. Non-CS topics add the evidence-type
table (type, meaning, credibility); the eligibility rules still apply.

## 6. Unifying lens

The section the whole report hangs on, shown before any branch. Contents,
in order:

1. **The lens itself**: a process, lifecycle, state transition, or tension
   axis along which the branches are ordered. One line first, then
   unpacked.
2. **Formalization** when the lens admits one: a transition chain
   (D → K_encoded → K_accessible → ...), a conditional probability
   (P(use f | model, query, prompt, context, reasoning, decoding)), a
   policy (π(retrieve | query, state)). A formula earns its place by making
   explicit what varies and what is held fixed; one that restates the
   prose is deleted.
3. **Why it beats the naive framing**: name the naive framing ("the model
   has / does not have fact f"), then a bulleted list of corpus
   observations the naive framing cannot account for.
4. **The stages or layers it yields**, one line; each branch later names
   which stage it covers.

The lens replaces a taxonomy table. Branches may overlap; overlaps are
named in the text, and where an overlap is growing it is reported as a
finding. A stage with little eligible literature carries a coverage-limit
statement; distinguish research scarcity from screening effects. Do not pad
it. If the lens or major branch order changes, obtain framework re-approval.

## 7. Branch sections

Heading = "Branch N — [theme]: [thesis or question]". The subtitle states
the branch's judgment or question in one line, for example "Recall Does Not
Guarantee Utilization" or "When Does Historical Evidence Become Stale?".
English headings work with Chinese prose; Chinese versions are optional.
Roman numerals for branches, decimal numbers for sub-sections. Each
substantive sub-heading must answer an RQ dimension and advance the approved
argument. A heading with no distinct role is merged or removed.

### Section openings follow their child headings

Every body section with substantive child sections starts with a local
roadmap before its first child heading. Apply this recursively to nested
sections, including cross-branch synthesis and the tail, not just branches.

1. Open with the shared problem and why it needs to be decomposed.
2. Introduce each immediate substantive child heading, in the actual order,
   and state the question it answers. Reuse its core English term or full
   heading. A short **heading term + question** list is the default when it
   improves navigation; flowing prose is fine when the mapping stays clear.
3. Explain the relationship: progression, dependency, complementary views,
   or comparison. Do not invent a historical progression or force disjoint
   categories when the sections overlap.

Preview only this level's substantive children, not all descendants,
References headings, TL;DR titles, or a closing judgment block. Keep the
opening compact and problem-led; save detailed findings for the evidence.
Use the actual number of child topics, not a forced set of three. After
renaming or reordering sections, update their parent opening too. Leaf
sections retain the comparison-led opening and TL;DR rhythm below; ordinary
paragraphs do not each need a roadmap.

Internal structure, the same in every branch:

1. Place the branch on the lens, then connect its actual child questions in
   the opening roadmap above. Do not jump from a branch heading straight to
   the first child or start with unrelated general background.
2. Sub-sections ordered by paradigm progression (the framing that opened
   the direction, the correction that followed, the current frontier), not
   by paper. Sub-section titles name the stage or the move, for example
   "From Accuracy to Consistency: Why Does Rephrasing Change the Answer?".
3. Within each literature sub-section, use the following rhythm:
   - Open with a synthesis paragraph comparing the works on explicit axes.
     First mention uses the **full paper title**; later mentions may use the
     short title. Authors, venue, and links belong in the local References.
   - Expand key papers in separate blockquotes headed `> **Short title**`,
     followed by a blank quote line and a self-contained TL;DR. Give the
     motivation, method, evaluation conditions, and concrete finding in your
     own words. Keep essential qualifications with the result and discuss
     broader criticism and cross-paper implications in the surrounding prose.
     Follow the [paper summary guidance](synthesis-framework.md#branch-rhythm).
   - Close outside the quotes with what the works jointly establish, what
     remains unresolved, and why the next section follows. Do not repeat the
     opening paragraph or turn the section into disconnected paper summaries.
   - Append `#### References` after this closing transition (section 14).
4. When the branch has moved, the shift may use a two-line blockquote
   ("> 过去：... / 现在：..." or "> Where is X stored? → Which pathways make
   X accessible under condition C?"). At most one shift block per branch;
   this limit does not apply to the paper-explanation blocks above.
5. Tables (synthesis-framework, Table design): a paradigm table when the
   branch compares routes; a paper table when three or more works compare
   on the same dimensions. Five method names in one sentence with no table
   behind them is the signal that a paper table is missing.
6. A named **judgment block** closing the branch, as a `###` heading named
   for what it does: Remaining Questions / Key Takeaway / Research Trends /
   Assessment. Chinese equivalents are optional. Pick the one that fits;
   one per branch is the minimum.
   The trend map and candidate directions are mined from these blocks.
7. Keep each sub-section's References local to its explanation. No separate
   reference list is needed for a branch judgment that only synthesizes the
   preceding sections without citing additional papers.

Coverage bar: three or more eligible, verified works per branch. After a
targeted re-scout, a thin branch opens with a precise limitation ("按本次纳入
规则，这一方向仅有…篇符合条件，覆盖受到…限制"), or is merged after approval
of the changed framework. Never pad it with excluded works or describe a
screening shortage as a field-wide absence.

## 8. Cross-branch synthesis

Heading: "Cross-Branch Synthesis: [the main question now]". Each
sub-heading is a declarative claim, not a topic: "Storage and Retrieval
Require Separate Evaluation", not "Storage and Retrieval".

Content is cross-branch only: trends two or more branches share; tensions
between one branch's conclusion and another's premise; methodological
problems the core papers have in common; overlaps that are dissolving the
boundary between branches; an isomorphism table when two branches turn out
to be the same problem in different clothing (parametric knowledge ↔ agent
memory). Not a recap of the branches.

## 9. Open problems

Heading: "Open Problems". Each OP is a `###` heading with a number and a
name, then:

- one or two sentences on why it is open and which branch evidence makes it
  open;
- "可研究：" followed by three to five concrete sub-questions.

Specific and literature-backed, never "more research is needed":

- Weak: "this direction needs more study"
- Strong: "known / unknown labels flip under option shuffling (Branch II),
  so no stable operational definition of knowledge state exists; 可研究：a
  state vector over recognition / recall / thinking-assisted recall /
  application; intervention-response definitions; ..."

Absence claims need evidence too: "no work retrieved" is only writable
after the search actually looked. "No eligible work remains after screening"
is a coverage limitation, not evidence of an open research problem.

## 10. Trend map

Heading: "Trend Map: Research Directions in [year]". One table, one row
per direction (usually one per branch, merged or split where the field
clusters differently from the branches). Columns:

```
| 方向 | 核心问题 | Research 深度 | 与其他方向连接度 | [year] 判断 |
```

The two rating columns use a five-step scale (★★★★☆). The judgment column
is mandatory prose and is what makes the ratings defensible: it restates
the branch's judgment block in one phrase ("从 binary QA 转向 state
estimation"). A row whose ratings have no judgment phrase is deleted. Bold
the judgment of the two or three rows the survey recommends investing in.

## 11. Reading route

Heading: "Reading Route: [reader goal from the brief]". Tiers,
each a `###` heading with the paper count:

- **Tier 0**, the historical spine: six to ten works in reading order, from
  the earliest framing to the first corrections. Closes with "读完会理解
  [the foundational tensions]" in one line.
- **Tier 1**, the works that matter most for the reader's stated goal: the
  brief's intended reader decides this tier. Closes with the one-line
  problem chain these works assemble.
- **Tier 2..k**, one per major branch: six to ten works each, one closing
  line on what to watch for while reading ("重点观察研究范式如何从定位变成
  机制竞争").

Every work in a tier appears in an eligible References list; the route selects,
it never introduces. Historical status does not waive code or acceptance.
The six-to-ten counts are targets only: keep fewer eligible works and state
the limit, or mark a tier empty if none qualify. Works are listed by short
title, author, year; no URLs here (they live in the local References lists).

## 12. Candidate research directions

Heading: "Candidate Research Directions". Open with the ranking criterion
(depth, remaining room, and potential for a continuous research line, not
ease of execution), then connect the actual candidate questions in order.

Five to eight candidates, each a `###` heading with a letter and a name,
then three bolded fields:

- **问题**: the research question in one sentence.
- **桥接**: the branches it connects, as "A × B × C"; two or more.
- **优点** or **风险**: one line that justifies the rank.

The survey identifies candidates for a later feasibility assessment. Rank
them on the evidence and open problems established in the survey.

## 13. Conclusion

Heading: "Conclusion: Answers to the Research Questions". One `###` per RQ, answered from the
body's evidence in hedge-ladder wording; no new citations, no new evidence.
The final paragraph states what the survey contributes: the lens, the
exposed tension, or the mapped gap, not "we wrote a survey". Optionally a
boxed one-line programme when the lens formalization supports it
(estimate state → choose operation → re-evaluate).

## 14. Citations and References lists

Use local, unnumbered `#### References` lists after each literature
sub-section's explanation and closing synthesis. Do not collect all links
only at the end of the report or insert a bibliography after every paper
blockquote. Keep References outside the quote blocks.

**In-text**: **Full paper title** at first mention, the short title afterwards.
The surrounding prose explains how the papers relate; no bracketed citation
numbers or repeated author/venue strings are needed.

**Reference entry**: one Markdown bullet per paper, with author, bold full
title, linked venue and year, and the code link on the same source line:

```markdown
#### References

- Liu et al., **Lost in the Middle: How Language Models Use Long Contexts**, [TACL 2024](https://aclanthology.org/2024.tacl-1.9/), [github](https://github.com/nelson-liu/lost-in-the-middle)
- Modarressi et al., **NoLiMa: Long-Context Evaluation Beyond Literal Matching**, [ICML 2025](https://proceedings.mlr.press/v267/modarressi25a.html), [github](https://github.com/adobe-research/NoLiMa)
```

These entries illustrate the requested layout, not a mandatory reading list.
Recheck any paper selected for a real report using the [citation protocol](citation-protocol.md).

Rules:

- Use the verified venue and year as the link label. The link goes to the
  official paper, proceedings, or accepted-decision page. An optional arXiv
  reading link can follow it, but never label an arXiv page as acceptance proof.
- For eligible arXiv-only work, use `[arXiv Year](verified-arxiv-url)` instead
  of an invented venue. The twelve-month acceptance cutoff still applies.
- Use `[github](verified-code-url)` for GitHub, `[code](verified-code-url)`
  for other hosts, and `[github (third-party)](...)` or `[code (third-party)](...)`
  for third-party implementations. Never invent a link or link a placeholder.
- If no verified code is available, omit the code link only for a paper
  within the six-month allowance. Older papers without code remain excluded.
- First-release dates, date-source URLs, detailed acceptance checks, and
  inclusion decisions remain in the internal screening record. Do not append
  a per-paper eligibility receipt line to References. Methodology and Scope
  still discloses the policy, cutoffs, and aggregate coverage limits.
- Include all and only papers cited in the sub-section's prose, paper blocks,
  or tables. Each entry's title and links must match the verified work.
  Use first author et al. for more than three authors.
- Repeating a paper in different sub-sections is allowed when both discuss it;
  deduplicate within each References list. A cross-reference suffices when a
  later section only points back to an earlier discussion.

## 15. Formatting discipline

1. Section headings carry a judgment and an RQ role: branches as
   theme：thesis, synthesis sub-headings as claims, open problems as named
   gaps. English headings are allowed throughout a Chinese report. Parent
   openings must track the child headings' terms, order, and logical relation.
   The approved logic determines headings, not a generic topic list.
2. No emoji. Highlight markup (==...==) is reserved for the reader's own
   annotation and is never generated.
3. Bold for core judgments, first-mention paper titles, and first
   occurrences of key terms.
4. No boilerplate openings ("With the rapid development of AI..."); open
   with a concrete fact or a named work.
5. Use titled blockquotes for key-paper explanations, framed by synthesis
   prose. Optional paradigm-shift blockquotes (过去 / 现在, or question →
   question) are limited to one per branch; paper blocks have no such cap.
6. Formulas only where they make explicit what varies; one that restates
   the prose is deleted.
7. Mixed-language text keeps technical terms in English with a half-width
   space between English and Chinese.
8. Evidence strength is carried by wording (the hedge ladder), never by
   explicit labels.

## 16. Length

No hard cap. Long enough to answer the RQs and to make the tail sections
(trend map, reading route, candidates) stand on their own. Self-check per
paragraph: deleting it must hurt an RQ's answer or a tail section, or it
was padding. Relevant works support the body and its local References;
unused candidates remain in the internal research record. Do not add a
further-reading section merely to display everything retrieved.
