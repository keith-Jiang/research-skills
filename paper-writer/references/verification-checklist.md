# Delivery verification checklist

## Table of contents

1. Step 1: source recall check
2. Step 2: inline checks (literature, facts, evidence matching,
   cross-section, AI-trace, formulas and tables, delivery format)
3. On failure

Run before delivery. Full papers walk every item explicitly; single sections
or paragraphs run the same pass mentally.

## Step 1: source recall check

Go through the draft claim by claim and ask of each factual statement: where
did this come from? The only acceptable answers are the user's materials, this
session's retrieval results, or L0 field common knowledge (no numbers, names,
or comparisons).

- Consult the author's records for claims about this study and verified
  literature for claims about prior work. Narrow or omit a claim that still
  lacks support. Raise a necessary author question outside the manuscript.

## Step 2: inline checks

### 2.1 Literature

> Citation **existence and metadata** are owned by the independent
> verification pass for cited full papers, multi-section or Final drafts, or
> three or more citations. The trigger table in the verification ladder governs.
> For a light fragment, check the items below directly. Apply the verifier's
> decisions to the affected citations when an independent pass ran.

- [ ] Every in-text citation mark traces to the user's materials or this
      session's retrieval?
- [ ] No reference generated from model memory?
- [ ] No invented methodological descriptions of cited work (a review cited
      as a "meta-analysis")?
- [ ] In-text marks present where sources are used (not a bare reference
      list with uncited entries)?
- [ ] References match in-text citations bidirectionally in the chosen style?
- [ ] Each entry carries author, title, venue, year (unconfirmable entries
      dropped; nonessential missing fields omitted)?
- [ ] Citation format consistent (numeric citation-sequence by default, or
      the user's requested style)?

### 2.2 Facts

- [ ] Institutional details (policy rules, program mechanics) all from user
      input, none supplemented?
- [ ] Case citations and statute numbers only from user input, never from
      memory?
- [ ] Scientific comparison values sourced?
- [ ] No invented statistics (covariate p-values, aggregation indices)?
- [ ] No invented procedural detail: scale item counts, anchors, consent
      procedure, software versions, administration dates, missing-data
      rates, implementation parameters?
- [ ] No application scenarios the user never mentioned?
- [ ] No mechanisms, physical principles, or causal explanations the user
      never described?
- [ ] No magnitude or scale descriptions the user never gave (hundreds of,
      fewer than ten, tenfold, order of magnitude)?

### 2.3 Evidence matching

- [ ] Every strong judgment has evidence or an explicit boundary?
- [ ] No metadata-level (L3) source written up as a full-text-level claim?
- [ ] Can a reader distinguish a completed result, a completed pilot and an
      unrun plan wherever any of them is mentioned?
- [ ] Does each contribution trace to evidence appropriate to its type, such
      as a definition, source, artifact, proof, or real comparison?
- [ ] Are direction, magnitude, statistical inference and component attribution
      each supported at the level asserted?
- [ ] Draft-mode planning data confined to tables and marked as planning
      data?

### 2.4 Cross-section

- [ ] Does the Abstract stand alone with the main supported observation? Does
      the Introduction motivate the question and the promised contribution?
- [ ] Side by side with those passages, does the Conclusion give the answer
      in scope? If a sentence only restates the Abstract's comparison in new
      words, revise it. Keep a number when it is needed to answer the question.
- [ ] Do the Methods explain the study, and do the reported experiments
      actually test the claims attributed to them?
- [ ] Does the Discussion distinguish observation from supported interpretation,
      including when Results and Discussion share a heading?
- [ ] Does each limitation connect a known condition to a particular inference?
      Is a missing detail in the author's notes handled as a delivery question?
- [ ] For completed work, does Discussion state what remains unexplained?
      Is any proposed next study confined to the Conclusion's optional last
      sentence, with no separate Future Work section?

### 2.5 AI-trace and cleanliness

- [ ] Can a reader follow the reasoning from sentence to sentence? Replace
      a stock transition with the specific connection if a step is unclear.
- [ ] Does each contrast or aside add a real distinction? Trim an empty
      negative clause, decorative quotation marks, or an interrupting dash
      while preserving exact quotations, negative results, and scope.
- [ ] Scanned against the AI-tone guardrails list?
- [ ] No inflation words (innovative, pioneering, groundbreaking) without
      evidence?
- [ ] Verb strength matches evidence strength?
- [ ] No internal scaffolding leaked into the prose?
- [ ] Zero bracketed placeholder tags of any kind, any variant?
- [ ] No process preambles ("Let me first analyze...", "Based on the
      evidence collected...", or any-language equivalents)?

### 2.6 Formulas and tables

- [ ] Display math in `$$...$$`, inline in `$...$`, no bare subscripts or
      HTML tags?
- [ ] Symbol explanations match the equation's symbols exactly?
- [ ] Structured data in tables, not run-on prose?
- [ ] Tables have caption, headers, units; captions not fused into body
      text?
- [ ] Draft-mode placeholder tables structurally complete (headers and
      units, `--` in value cells), not a vague "table pending"?
- [ ] No markdown bold, italics, or emoji inside paper prose?

### 2.7 Delivery format (full papers and multi-section drafts)

- [ ] Does the product need file delivery? (single paragraph or section:
      conversation output suffices, skip this block)
- [ ] If files: the draft written to the workspace as Markdown or LaTeX?
- [ ] If files: working ledgers (evidence map, tracing table) in separate
      files, not embedded in the prose?

## On failure

- A failed item: fix, then deliver.
- Unfixable without user materials: state the gap plainly in the delivery
  note; never dress the draft up as final.
- Final mode with any failure: do not call it submission-ready.
