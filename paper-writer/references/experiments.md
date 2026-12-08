# Experiments and Results

Read the research questions and the actual records of the evaluation. Identify
which comparisons ran, the conditions they share, and where the corresponding
values or observations can be inspected. Put the common setup first and order
the findings by the questions the available evidence can answer.

## Evaluation setup

Give the tested task, evaluation unit, data and split, systems or conditions,
baseline selection, metric definition and direction, and the comparison
protocol. Include uncertainty estimates, repeat counts, budgets and execution
conditions when available and relevant. For a benchmark whose Methods already
defines the scoring protocol, refer back to it and describe the settings of
this run. If the user asks for Results alone, refer to an existing setup and
include only the conditions needed to interpret each observation.

## Choose the comparisons

| Question in this paper | Evidence that can answer it | What the paragraph can say |
|---|---|---|
| How did the complete systems compare? | Matched evaluations with a defined metric, comparator and test condition | Report the measured difference and its scope. Identify meaningful exceptions. |
| What does a component contribute? | An ablation or other comparison that isolates the change | Describe the difference under that intervention. If several things changed, attribute the comparison to the combined change. |
| Where does a benchmark distinguish performance? | A documented breakdown by task, difficulty, or category with interpretable metrics or counts | State which distinction is visible and how aggregation affects the reading. |
| Which errors occur? | Analyzed cases or annotated errors | Describe an observed pattern. A selected example illustrates a failure. A prevalence claim requires a defined set of cases and a denominator. |
| How do cost, robustness or sensitivity vary? | Measurements under specified budgets, perturbations, or parameter changes | State the trade-off over the tested range. An accuracy table alone carries no timing or robustness claim. |

Use the rows that serve the paper's actual questions and materials. A
benchmark can yield a useful characterization without a winning method.
For another empirical study, the analogous comparison can be a prespecified
contrast, an association under a defined model, or a documented qualitative
pattern. Report the evidence appropriate to that design.

## Write a result paragraph

Open with the question or contrast. Identify the table, figure or run if it
has an actual label. State the observation in its units, including relevant
mixed or null outcomes. Use past tense for a completed comparison. Close with
the empirical answer to that question.
Reserve mechanism and broader interpretation for Discussion. In a combined
Results and Discussion section, an interpretation may follow immediately
when its evidential basis is clear.

Check comparability before subtracting values. An accuracy change from 72%
to 75% is three percentage points. In this illustrative case, if only the
complete systems were tested, that difference belongs to the system comparison.
It supplies no estimate for an individual component. “Statistically significant”
requires an appropriate reported analysis. Similar point estimates alone do
not establish equivalence.

## Incomplete evidence

Keep completed pilot observations tied to their sample, run and uncertainty.
When drafting completed Experiments, an unrun ablation means attribution
remains open. Include the prospective procedure when the user asks for an
experimental plan or protocol. In a manuscript reporting results, reserve
any proposed follow-up for the Conclusion's optional closing sentence. If
the status of a table is unclear, resolve it with the author or omit the
affected finding. Report a confirmed qualitative observation at its stated
scope. Strength of effect, generalization and causal attribution
each require support of their own. These boundaries also govern the Abstract,
Introduction, Discussion and Conclusion.
