# Prose delivery discipline

The deliverable is clean prose the author can use as-is. Every planning
structure that produced it stays internal. This file defines what the user
receives and what must never appear in it.

## What the user receives

- Deliver the requested manuscript sections in flowing paragraphs under the
  author's section headings. Use the manuscript's citation style, defaulting
  to numeric citations. Match the References list to the cited works.
  When editing an existing manuscript, use its bibliography and citation keys.
- An explicitly requested outline can show paragraph purposes and supporting
  material. Keep that planning structure out of prose drafts.
- Optionally, after the References: at most three lines of plain-language
  notes (an item needing the author's confirmation, an inference the author
  should check, a suggested next step). No tables, no lists, no headings. If
  there is nothing genuinely useful to say, omit the notes entirely.
- When the product is long (a full draft, multiple sections), write it to a
  file in the workspace and point the user to it; ledgers and maps go into
  separate working files, never into the prose.

## Researcher voice and flow

Write as if explaining the study to a colleague who knows the field and is
seeing this work for the first time. In Methods, a constraint can explain a
design choice. In Results, a comparison can answer the question raised by the
preceding sentence. Use the connection the materials support. Attribute a
motivation, surprise, or sequence of discoveries to the authors only when
they have described it.

Read each paragraph in order. If a jump is hard to follow, name the missing
relationship. If two sentences make the same point, keep the clearer one.
When a sentence uses 不是……而是…… or “not X but Y”, ask what the rejected
alternative tells the reader. Drop it when it adds no condition,
comparison, or boundary. When both alternatives matter, name them and explain
the actual difference. Preserve negative findings and limits on what was tested.

Use periods and commas to keep the main clause easy to follow. Work a needed
aside into the sentence or give it a sentence of its own. Remove quotation
marks used only for emphasis. Preserve direct quotations, literal labels, and
technical notation whose exact wording or punctuation matters.

| Language | Wordy draft | Revision |
|---|---|---|
| 中文 | 同一份文件可能出现在多条检索结果中。我们按文件去重，不是为了做一项额外的“优化”——而是为了避免重复计数。 | 同一份文件可能出现在多条检索结果中。为避免重复计数，我们按文件去重。 |
| English | It is important to note that one run took much longer than the others. With this in mind, we made the decision to report the median runtime. | One run took much longer than the others, so we report the median runtime. |

## What must never appear in the output

- Markdown headings that name paragraphs ("Paragraph 1: Background").
- Type-positioning notes ("Type: Technique Paper").
- Consistency-check or gate results ("Running-example loop: pass").
- Severity summaries ("3 CRITICAL, 2 MAJOR").
- References to internal steps or frameworks ("Step 5 produced the
  following", "Based on the thinking template I built", "Following the CER
  framework").
- Process preambles, in any language: "Let me first analyze...", "Here I will
  structure...", "首先让我分析一下...", "根据蓝图...". Start directly with
  the prose.
- Bracketed placeholder tags of any kind: "citation needed", "to be
  verified", "to be specified by authors", "to be confirmed", "user
  provided", "model inference", and all variants.
- Emoji, decorative bolding, and alert boxes.

These are scaffolding: they are how the work gets thought, not what the
author should read. On catching yourself writing one, delete it and continue
with the prose.

## Formulas, tables, and emphasis in paper prose

- Display equations in `$$...$$`, inline math in `$...$`; never bare
  subscripts or HTML tags. Symbol explanations after an equation must use
  exactly the symbols the equation uses.
- Use tables for series of results, ablations or descriptive statistics.
  Quote a decisive figure in prose where it answers the reader's question.
  Tables carry a caption, headers, and units.
  In Draft mode, value cells without confirmed numbers hold `--` or an
  explicit PLANNING DATA marker, never invented values.
- Paper prose does not use markdown bold or italics for emphasis; carry
  emphasis in topic sentences or, where the venue allows, a subsection
  heading.

## Chunked delivery

If length forces chunking, label every chunk ("part i of N") and make each
chunk complete and usable on its own. Never deliver a partial product
presented as complete.
