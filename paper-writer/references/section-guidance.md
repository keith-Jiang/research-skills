# Writing each section

Use the target manuscript's headings and order. Start with the guide for the
requested section. For an existing draft, read the adjoining text and reuse
its definitions, research questions, figure labels, and actual references.

## Abstract

Write a self-contained account for someone who may read only this paragraph.
State the problem or gap, what the authors did, the most informative finding,
and its immediate significance. Choose the comparison that answers the main
question. Include the metric, comparator, direction and a number when the
evidence and word limit support it. A qualitative or theoretical contribution
can instead name the documented pattern or established result. For a protocol,
describe the question and planned analysis in prospective language.

Use the venue's word limit and structured headings when supplied. For a full
manuscript, write this section last. Avoid unexplained acronyms and table or
section references that would require opening the paper.

## Introduction

Use the [Introduction guide](introduction.md) for positioning, the six moves
of a technical Introduction, a benchmark or non-STEM opening, or an outline.
Its endpoint is a question and a defensible contribution the body will deliver.

## Related Work

Group genuinely comparable work by the distinction that matters to the paper,
such as the task definition, assumptions, evidence source, or evaluation design.
Within a group, explain what the works have in common, compare the relevant
choices with citations, and locate the present study on that dimension. Give
credit for overlap as well as differences. Each attributed method, result, and
limitation needs support at that level of detail. A missing detail in the
available abstract is a gap in the writer's evidence about that paper.

For a benchmark, compare what existing evaluations measure, their units,
coverage, and scoring protocols where documented. For a short related-work
paragraph inside the Introduction, choose only the comparison needed to
establish the opening gap.

## Methods

Choose the sequence that follows the contribution. Include only components of
the actual study, with enough detail for the reader to reconstruct key choices.

| Contribution | Useful order and level of detail |
|---|---|
| Technique or system | Define the task, inputs, outputs and objective. Walk through how one input becomes an output. Explain each consequential design choice, the constraint it addresses, how it works, and which implementation details affect reproduction. Describe training and inference separately when they differ. |
| New problem or setting | Define the objects, constraints, admissible inputs and outputs, and criterion for a valid solution. Explain how the study instantiates the formulation. Use a supplied example where it clarifies a boundary. |
| Benchmark or dataset | Define the evaluation target and unit. Describe sourcing and selection, construction or annotation, quality control, splits and scoring as applicable. Make the evaluation protocol reproducible. The Experiments section then specifies the systems and comparisons used with that protocol. |
| Other empirical study | Describe design, sample or corpus, selection, data collection, measures and analysis. Explain decisions that affect interpretation, including ethics or consent where documented and relevant. |
| Formal, interpretive, or review work | Follow the proof strategy, source selection and reading procedure, or search and synthesis method appropriate to the material. State the assumptions on which the argument rests. |

Use the author's equations and symbols. Define each symbol at first use and
explain what the formalism does. If a required equation, protocol, or parameter
is missing, explain what is known and flag the specific gap outside the prose.
A cited protocol can supply implementation details only if it actually
contains them. Replace phrases such as “under standard conditions” with the
documented conditions a second team would need.
A stated design rationale belongs here. An empirical claim that the design
improves outcomes belongs with the comparison that tests it.

## Experiments

Use the [Experiments guide](experiments.md) for a complete evaluation chapter,
a standalone Results section, a benchmark analysis, or a combined Results and
Discussion. Organize the available comparisons around what they can answer.

## Discussion

Start from the finding that changes how the question should be understood.
Interpret it in light of the study design, compare with relevant prior work,
and examine competing explanations supported by the materials. An explanation
given by the author can be labeled as a hypothesis when the data cannot
distinguish it from alternatives. An aggregate score alone cannot establish
which component produced an effect. For a combined Results and Discussion,
place the bounded interpretation directly after its supporting observation.

With a separate Limitations section, mention a constraint here only where it
changes the interpretation of a particular finding. Put the fuller account
of how it restricts inference in Limitations. If the author has a follow-up
study planned, explain which interpretation is still open here. The plan
itself belongs in the optional closing sentence of the Conclusion.

## Conclusion

Read the Introduction's question, the actual findings, and the existing
Abstract. Start from the answer the evidence permits. Synthesize the decisive
findings when they jointly qualify that answer, then state the condition or
implication the reader should carry away. Reuse a number when it is itself
the answer or when omitting it would make the answer ambiguous. A compact
answer can stand alone. If the author identifies a concrete open question
that follows directly, it may occupy the last sentence. Do not create a
separate Future Work heading.

## Limitations

Identify a documented feature of this study, the specific inference it
constrains, and what can still be said within that boundary. For example,
a test corpus drawn from a single genre establishes performance in that genre
while leaving transfer across genres unmeasured. A missing intervention can
limit attribution even when an overall comparison is sound. Use conditions
established by the author's materials. A detail absent from the notes is a
question for the author, not evidence that the study omitted the procedure.

Write this as its own section when requested. For a venue that folds it into
Discussion, use the same reasoning there. In the Conclusion keep only a scope
qualifier necessary to state the answer accurately.

## Abstract, Introduction, and Conclusion together

Read the three passages side by side. Give the Abstract the headline observation,
the Introduction the reason for asking the question, and the Conclusion the
bounded answer or implication. A wording change alone does not give a repeated
claim a new role. Neither a quota on repetitions nor a forced new claim resolves
the overlap.

In this illustrative example, accuracy rose by six percentage points on long
documents and stayed similar on short documents.

| Passage | How the same evidence serves a different reader need |
|---|---|
| Introduction | “An overall accuracy score conceals whether the benefit varies with document length. We therefore evaluate short and long documents separately.” |
| Abstract | “Retrieval raised accuracy by six percentage points on long documents. The two systems had similar accuracy on short documents.” |
| Conclusion | “In this evaluation, the benefit was concentrated in long documents. The length distribution of a test set therefore matters when interpreting its aggregate improvement.” |

For a single-section request, draw comparisons with whatever neighboring text
is available. If the other sections have yet to be written, use the stated
research question and results and draft the requested section directly.

## Title wording

When a title is requested, name the searchable task, object, or phenomenon
and the design or setting that makes the work distinctive. A direction of
effect in the title needs the same support as the corresponding claim in
the body. An author-supplied system name can accompany the terms a reader
would actually search for.
