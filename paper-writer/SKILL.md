---
name: paper-writer
description: >-
  Draft a research manuscript, a single section, or a paragraph from the author's
  materials. Covers Abstract, Introduction, Related Work, Methods, Experiments
  or Results, Discussion, Conclusion, and Limitations. Also drafts, outlines,
  or restructures an Introduction. Use for technical, benchmark, empirical,
  and non-STEM papers when the user wants manuscript prose or an explicit outline.
license: CC-BY-NC-SA-4.0
---

# Paper Writer

Start with the requested section and the materials already available. Deliver
manuscript prose by default. An explicit outline request gets an outline.

## Choose a section

Use the author's headings, venue format, order, length, and requested language.
For a full empirical or technical paper with no specified structure, the rows
below give the default sequence. A fragment takes only its relevant route.
Preserve combined sections and the conventions of the author's research method.
For a requested manuscript title, use the [title guidance](references/section-guidance.md#title-wording).

| Requested section or alias | What the reader should learn | Drafting guide |
|---|---|---|
| Abstract (Abs) | The question, approach, principal observation and its significance in miniature | [Abstract](references/section-guidance.md#abstract) |
| Introduction (Intro) | Why the gap matters, what question follows, and what the paper contributes | [Introduction](references/introduction.md) |
| Related Work (Literature Review) | Where this paper sits relative to specific, verified work | [Related Work](references/section-guidance.md#related-work) |
| Method or Methods (Methodology) | How the algorithm, benchmark, or study was constructed and can be reproduced | [Methods](references/section-guidance.md#methods) |
| Experiments, Evaluation, or Results | What was tested, what the comparison showed, and which claim it supports | [Experiments](references/experiments.md) |
| Discussion | How to interpret the findings and which explanations the evidence can distinguish | [Discussion](references/section-guidance.md#discussion) |
| Conclusion | The answer to the opening question within the tested or argued scope | [Conclusion](references/section-guidance.md#conclusion) |
| Limitations | Which feature of the study restricts which inference, and why | [Limitations](references/section-guidance.md#limitations) |

For a standalone Abstract, Introduction, or Conclusion, read the other two if
available and locate the actual evidence in the body. For a full paper, draft
the Abstract after the body and reread all three together. Apply the
[three-section comparison](references/section-guidance.md#abstract-introduction-and-conclusion-together).
For a manuscript reporting completed work, place any research outlook in one
optional final sentence of the Conclusion. Discussion and Limitations explain
what the present evidence leaves open. Use no standalone Future Work section.

## Establish the evidence and argument

1. Read the notes, existing manuscript, figures, tables, protocols, and logs
   relevant to the request. Let the source of the contribution guide the
   writing. A technique paper explains a design choice. A new setting defines
   a question and its constraints. A benchmark explains what can be measured
   and how. Other empirical work explains the design that supports an
   inference. For interpretive, legal, theoretical, or review work, plan
   paragraphs around a claim, evidence, reasoning, and the paragraph's role.
2. Match each claim to the author's materials, a source actually retrieved
   and read, or uncontroversial background. Trace measured findings to a real
   run, table, or author-confirmed observation. A plan supports future tense.
   A completed pilot supports a preliminary observation under its own
   conditions. See [Evidence discipline](references/evidence-discipline.md).
3. For claims about prior work, search as needed to establish coverage and
   verify support. Consult the supplied bibliography and full texts first.
   When external retrieval is appropriate, use scholarly search, web indexes
   or public literature APIs. Honor a request to use only supplied sources.
   Use the author's own records to resolve facts about this study.
   An unresolved detail can be omitted, narrowed, or raised in a delivery note.
4. For a full paper, keep the Evidence Map and section blueprint as separate
   working files. Map each promised contribution to the section and evidence
   that deliver it. For a single section, do this check internally.
5. Draft in the requested language. A Chinese journal or thesis calls for
   Chinese academic prose. Otherwise English is the default. In an existing
   manuscript follow its terminology, notation, citation keys, and language
   unless the user requests a change.

## Writing style

Write each section in the voice of a researcher explaining the study. Use the
author's own prose as a guide when available. Give the reader enough context
to follow how a question arose, why a choice was made, or what an observation
supports. Connect sentences through the subject under discussion.
Prefer concise, clear wording and keep the technical terms and qualifiers that
make a claim precise. Cut decorative punctuation and low-information contrasts
such as 不是……而是…… when a direct statement carries the point. See the
[Chinese and English examples](references/prose-delivery.md#researcher-voice-and-flow).

## Verify and deliver

- Apply the [delivery checklist](references/verification-checklist.md). Draft
  mode permits an empty value in an explicitly provisional table. A Final or
  submission-ready draft requires all central claims and necessary details to
  be resolved. Keep placeholders out of the prose and raise missing author
  input in a brief delivery note.
- Follow the manuscript's or author's [citation style](references/citation-style.md),
  defaulting to numeric citation sequence. With citations, use the
  [verification ladder](references/verification-ladder.md) for a full paper,
  multi-section draft, Final draft, or three or more citations. Use a fresh
  verifier when available and authorized. Follow the ladder's same-context or
  closed-book procedure when needed and disclose the actual verification level.
- For wording use the [style guardrails](references/ai-tone-guardrails.md) and
  [phrasebank](references/academic-phrasebank.md) as needed. When a shell is available, run
  `python3 "$SKILL_DIR/scripts/check_hard_bans.py" draft.tex` on the actual
  draft, substituting its path and the directory containing this SKILL.md.
  Resolve hits using the documented exemptions.
- Follow [prose delivery](references/prose-delivery.md). Return a paragraph or
  single section directly. Write a full manuscript or multi-section draft to
  the requested workspace file, using Markdown or LaTeX by default. An explicit
  introduction-outline request follows the outline format in the Introduction guide.
