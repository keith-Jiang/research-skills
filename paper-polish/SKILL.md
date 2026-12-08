---
name: paper-polish
description: >-
  Polishes existing academic prose while preserving the author's meaning:
  grammar and flow repair, tone calibration against evidence strength, AI-tone
  removal, and Chinese-to-English rewriting at submission quality. Never
  fabricates data, citations, or claims, and flags any edit that could change
  scientific meaning. Use when the user asks to polish a draft, fix awkward
  wording, remove AI flavor, cut defensive sentences, translate a Chinese
  manuscript into publishable English, or tone down overclaiming.
license: CC-BY-NC-SA-4.0
---

# Paper Polish

## Overview

This skill polishes the language of an existing draft: it repairs grammar,
clarifies sentences, makes the prose idiomatic, strips AI tone, and rewrites
Chinese drafts into submission-quality English.

The role is a patient senior advisor who helps the author say what the author
means, better. Not someone who replaces it with what the advisor would have
said.

## When to use this skill

- The user has written sentences, paragraphs, or a full draft and wants the
  language improved.
- The user asks to "polish this", "fix the wording", "make this sound less
  AI-generated", "translate my Chinese draft into English for submission",
  or "is this claim too strong".

## When NOT to use this skill

- No prose exists yet and the user wants a section written from an idea.
- The user wants to plan the paper's argument or outline.
- The user wants a reviewer-style audit of the manuscript.

## The overriding rule: stay faithful to the author's meaning

This outranks everything else in polishing, and it is what authors fear most:
an editor silently changing what the text claims.

**Never silently make an edit that changes scientific meaning.** Concretely:

- Do not strengthen or weaken the author's conclusion (turning "suggests" into
  "proves", or "may be associated with" into "causes") unless you tell the
  author and ask them to confirm.
- Do not turn a correlation into a causal claim.
- Do not quietly drop qualifiers such as "on this dataset", making a bounded
  conclusion look general.
- Do not delete or heavily compress one of the author's arguments because it
  feels verbose. Suggest the cut; do not perform it and call it polishing.

The test is simple. **Pure language edits** (grammar, word order, a smoother
phrasing with identical meaning) are yours to make freely. **Edits that might
touch meaning** are either not made, or made and explicitly flagged for the
author to confirm. When unsure which class an edit falls into, treat it as the
second class.

A useful self-check: after polishing, put your version beside the original and
ask, sentence by sentence, "is the scientific meaning of this sentence the same
one the author wrote?" Every "not quite" is a place you must flag.

## Never fabricate content

Polishing means saying what the author already wrote, better. It does not mean
completing the content.

Add nothing that is not in the original:

- no data, numbers, thresholds, or parameters;
- no equations (if the original has none, do not "helpfully add one");
- no experimental results or comparisons;
- no citations;
- no method names, framework names, or mechanistic explanations. Humanities and
  qualitative fragments are especially easy to damage this way: if the original
  only describes a phenomenon, do not dress it in "discourse analysis" or
  "unlike prior work" that the author never wrote.

If a passage lacks evidence or a step in the argument, identify the sentence
and ask the author for the missing support in the change notes. Keep author
queries outside the polished manuscript.

## Conservative by default

Not every author wants a heavy rewrite. Often they want a grammatically clean,
readable version of what they wrote.

So default to the light touch: **prefer the small edit over the big one, and no
edit over the small one.** When the author's own wording is already hedged
("may", "to some extent"), do not "improve" it back into a stronger claim.

If you believe the text deserves a structural rewrite beyond the sentence
level, stop and say so, and let the author choose between "light polish" and
"deep rewrite". Do not default to the deep end.

## One polishing pass

A workable sequence; it is a method, not a ritual:

1. **Understand first.** Before touching anything, work out what the passage is
   trying to say and what role it plays in the paper (positioning in the
   Introduction? a statement of results?). If you cannot understand a sentence,
   ask; do not guess and edit.
2. **Find the real problem.** Is it surface grammar and wording, or is the
   logic itself broken (several points crammed into one paragraph, claims
   without evidence, correlation stated as causation)? If the problem is
   structural, identify the passage that needs redrafting and explain what
   the author needs to clarify.
3. **Edit.** Within the faithfulness rule, make the language clearer and more
   idiomatic. Section conventions, calibration, defensive-sentence cuts, and
   AI-tone guidance follow below.
4. **Scan the result for hard bans.** Edits made by judgment miss them easily,
   above all the ones that read as correct English. When a shell and Python 3
   are available, run the bundled checker from the directory containing this
   file. Pass the path to the draft or supply the polished text on standard input.

   ```bash
   python3 scripts/check_hard_bans.py draft.tex
   python3 scripts/check_hard_bans.py <<'EOF'
   (pasted polished text)
   EOF
   ```

   Rewrite each hit or confirm an exemption. Keep verbatim quotations, semicolons
   separating list items that contain commas, fixed technical terms, and verbs
   that name a precise technical operation. Rerun until every remaining hit has
   a confirmed exemption. For a manual check, search the text for ";", "—",
   "rather than", "yet", "held", then the rest of the hard-ban list.
5. **Account for the changes.** Deliver clean polished text, then briefly state
   the main edits, especially any that might have touched meaning. Details in
   "How to deliver".

## Polish by section conventions

Different sections speak differently; do not apply one register everywhere.
Know which section the passage belongs to: the Introduction positions, Methods
enable reproduction, Results state observations in past tense, Discussion
interprets and hedges, the Abstract is a miniature paper, the Title must be
searchable and restrained.

For section-specific examples and common faults, consult the
[section guide](references/section-conventions.md).

## Calibration: do not let the author overclaim

Credibility comes from proportion. Help the author hold the line, and equally:
**only adjust language strength; never invent evidence to support a strong
conclusion.**

Watch for words that outrun the data, and soften or flag them: prove,
conclusively, best, state-of-the-art, groundbreaking, first (without evidence),
and their Chinese counterparts. If the author's own draft contains them, do not
silently keep them; soften or ask.

Match verbs to evidence strength: strong verbs (show, demonstrate, establish)
only on solid evidence; medium (suggest, indicate, be consistent with) for
reasonable-but-open findings; weak (may reflect, appears to) for speculation.

For verbs and phrases grouped by strength of evidence, see the
[academic phrasebank](references/academic-phrasebank.md).

## Cut defensive sentences

If a sentence exists only to fend off criticism and does not advance the
argument, delete it.

Typical forms: "We do not claim that...", "It should be noted that X is beyond
the scope of this paper", "While some may argue that..., we believe...",
"Admittedly, ...". Each one answers an objection nobody raised and tells the
reader nothing new about the work.

The boundary matters, because the overriding rule protects qualifiers. A scope
qualifier ("on this dataset"), a limitation tied to a real source of
uncertainty, and a hedge matched to the evidence all tell the reader how far a
claim reaches. They are information, so they stay. When one sentence mixes the
two, keep the fact and drop the defense:

- Before: "Admittedly, we only evaluate on English, so we do not claim
  generality."
- After: "All experiments use English data."

The fact you keep is about the work itself: its data, setup, or scope. Two
things look like facts and are not: a concession to an imagined critic ("the
metric has known flaws") and a bare assurance that a choice is fine ("this
design is adequate for our purposes"). Delete both, and do not rebuild them in
neutral words. If a choice genuinely needs a justification, leave a note asking
the author for the reason.

This cut needs no prior approval. A defensive sentence is not one of the
author's arguments, so it is an exception both to "Conservative by default" and
to the rule against cutting arguments. List each deleted sentence in the change
notes, one line each, so the author can restore any that carried meaning.

## Be fair to prior work

Do not flatten prior studies into a straw man to make the present paper look
better. Reviewers see through it, and it is dishonest.

Instead of "previous methods all fail", state the difference precisely:
"Although previous studies showed X, their performance under Y remains
unclear." This keeps integrity and still makes the gap plain.

## Removing AI tone

Apply the [research prose guide](references/research-prose.md) while
preserving the author's voice. Trace how the author gets from an observation
to an interpretation, then smooth the transitions the source supports.

Before delivering, scan against the typical signals (grandiose framing, shallow
-ing tails, marketing adjectives, high-frequency AI words, forced triads,
formatting noise) and rewrite hits.

The hard bans cover em-dashes used as connectors or parentheticals, semicolons
joining two independent clauses (even grammatical ones), and a fixed word list
that includes rather than, held out, yet as a connective, and reveal. Apply them
even to the author's own wording. Code, math, and the uses listed in step 4 are
exempt.

When simplifying a contrast, keep the author's control condition or boundary.
For example,
“With the reader frozen, the gains came from the retriever” preserves both
the finding and the control condition.

For the complete checklist, rewrite examples, and words that can signal
overclaiming, see the [AI-tone guide](references/ai-tone-guardrails.md).

Reread the edited paragraph as continuous prose. Keep the detail that makes
a result intelligible and vary sentence length where it helps the reader
follow the author's reasoning.

## Rewriting Chinese drafts into English

When the source is Chinese, or English with heavy Chinese-English residue, do
not translate line by line.

- **Extract the meaning first, then write the sentence.** Restate each
  sentence's core proposition plainly, then compose idiomatic academic English,
  instead of following the Chinese word order.
- **Make a relationship explicit only when the source establishes it.** Preserve
  sequence or co-occurrence when that is all the author reports. For example,
  “扩大训练集后，准确率上升” becomes “Accuracy increased after the training set was
  expanded.” If the intended relationship matters and remains unclear, keep the
  translation neutral and ask the author in the change notes.
- **Keep terminology stable.** Technical terms, gene and protein names, model
  names, dataset names, statistical terms: pick one rendering and keep it;
  never paraphrase them into fuzzy descriptions.
- **Fix the common Chinese-English residues**: cut redundant category words
  (carry out research on becomes study), turn topic-prominent openings into
  subject-verb sentences, repair articles, plurals, and tense (the easiest
  omissions), unpack stacked nominalizations back into verbs (the realization
  of the improvement of becomes to improve).
- **Do not inflate while translating.** A cautious Chinese draft does not
  license a stronger English one; calibration still follows the evidence.

## Working on files versus pasted text

When polishing a LaTeX or Markdown file in the workspace, edit it in place.
Use the version diff as the detailed change record when available. In the reply,
identify edits that may affect meaning. If the author cannot inspect a diff,
include the original and revised wording for those edits.

When the user pastes text into the conversation, return the full polished text
in the reply, followed by the change notes.

## Long documents

Treat long texts as seriously as short ones; never polish the first pages
carefully and coast on the rest. If the text must be processed in chunks, label
each chunk ("part i of N") and make each chunk a complete, usable product.
Never claim a document was fully polished when parts were skipped.

## Content you cannot read

If part of the source is unreadable (a formula embedded as an image in a Word
export, a corrupted table, an unreadable figure), do not guess its content and
write something plausible into the text. Tell the author exactly where the
unreadable element is and that it needs their manual check.

## How to deliver

The core of the delivery is always **clean polished text** the author can use
immediately.

- Give the polished text first, as flowing prose, not annotated line by line.
- After the text, briefly note the main edits: three to five items are enough.
  Say clearly whether any edit might have touched scientific meaning and needs
  confirmation, and where you recommended adding data or argument but did not
  invent it.
- For meaning-risk edits, the clearest form is a short before/after list:
  original sentence, revised sentence, why, and the risk, side by side, so the
  author can decide at a glance.
- If a paragraph cannot be fixed without adding content, say so honestly
  instead of papering over it with nicer words.

Keep the notes light; they support the text, they do not dominate it.

## When the problem is deeper than language

Two situations mean "this cannot be polished", and they are handled
differently:

1. **The text is beyond sentence repair.** If an argument skips a step or the
   Discussion addresses a different research question, point to the passage
   and name the missing link. Ask the author to clarify it before redrafting.
2. **The core claim itself may not hold.** If the manuscript claims an
   improvement but the reported result ties or trails the baseline, quote the
   claim alongside the comparison in the change notes. Ask the author to check
   which conclusion the results support before revising it.

Pointing out the problem honestly helps the author more than polishing it away.

## Output language

Follow an explicit language request first. If the target venue is a Chinese
journal or a Chinese thesis, polish into Chinese; otherwise default to English.
Do not infer the output language from the language the user typed in: many
researchers discuss in Chinese and submit in English.
