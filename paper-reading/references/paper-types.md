# Reading guides by paper type

Choose the walkthrough and the evidence by the paper's main contribution.
For a hybrid paper, use the second entry where it bears on a central claim.
Use the traps below as questions to check against the source. Include a concern
in the note when it changes how the reader should understand a specific result.

| Paper type | What the reader should be able to walk through | What can establish the claim |
| --- | --- | --- |
| [Experimental](#experimental) | One input before and after the new operation | A matched baseline, a controlled ablation, or a failure case |
| [Theoretical](#theoretical) | The key proof step and where it uses an assumption | The theorem under its stated conditions, or a construction at the boundary |
| [Survey and review](#survey-and-review) | How the taxonomy classifies a representative work | Selection criteria, coverage, and works that test the boundaries of the categories |
| [Benchmark and dataset](#benchmark-and-dataset) | One raw item through construction, splits, and scoring | An annotation check or a baseline that tests whether the score measures the intended capability |
| [Empirical study](#empirical-study) | What varies, what is held fixed, and what is measured | A controlled comparison or a data slice where the pattern changes |

Use **🧪 Experiments** for reported experiments. When a paper develops its
argument through proof or synthesis, keep the emoji and name the evidence,
for example **🧪 Theorem and Assumptions** or **🧪 Evidence for the Taxonomy**.

## Experimental

Recognize it by: the core contribution is a model, algorithm, system, training
or inference strategy, data augmentation, retrieval augmentation, or decoding
strategy, and the claims rest on experiments. Signals in the text: benchmark,
SOTA, outperforms, ablation.

Read for:
- what the method actually does;
- what it changes relative to the closest prior work;
- why the method could plausibly work;
- whether the benchmarks, baselines, and metrics are reasonable;
- which claims the results actually support;
- in which settings the limitations would surface.

Figures and tables:
- Locate the method overview by its caption. Follow one input through the
  operation that changes it and identify its output.
- Locate the main comparison by its claim. Check which row, baseline,
  benchmark, and metric establish the difference.
- For an ablation, check which factors change together and which effect the
  comparison can isolate.
- Analysis plots: mechanism illustrations, attention maps, scaling or training
  curves.
- Appendix tables: hyper-parameters, dataset statistics, the full benchmark
  matrix.

For each figure or table used in the note, identify the claim it bears on
and the decisive cell, curve, or panel. If a control is missing, explain
how it affects that specific inference.

Common traps:
- Cherry-picked seeds: one seed or best-of-N, no variance or confidence
  interval.
- Unfair baselines: an old version, untuned hyper-parameters, mismatched scale.
- Test-set leakage: training data overlapping the evaluation set.
- Claims wider than the setting: run on one benchmark, scale, or language,
  written up as generally effective.
- Ablating only the easy parts while the key design goes unablated.
- Selective case studies that show only successes.
- Metric and claim mismatch: claiming better alignment while measuring only
  perplexity.
- Self-defined metrics that nobody outside can reproduce.
- Missing compute or cost comparison: 10× the compute, unmentioned.

The note must: state the benchmarks, baselines, and metrics; explain the key
ablations and controls; separate the experimental observation from the
authors' explanation of it; say which claims are well supported and which are
thin.

## Theoretical

Recognize it by: the core contribution is a theorem, lemma, proof, bound,
consistency or convergence result, generalization guarantee, or complexity
analysis. Signals: "we prove", "we show that", dense theorem-lemma structure.

Read for:
- the setting in which the problem is posed;
- the key definitions and assumptions;
- what the main theorem actually says, in words, not just the formula;
- the main line of the proof idea;
- the step where the technical novelty lives;
- the scope and limits of the conclusion.

Boundary: the goal is to understand the theory, not to verify the proofs line
by line. Do not write "the proof idea is clear" as if it meant "the proof is
correct". If the user asks specifically about correctness, say plainly that a
reading note does not establish it.

Common traps:
- Strong assumptions hidden in lemmas: the main theorem looks clean, and the
  condition that makes it work sits in the middle of a lemma's proof.
- Vacuous bounds: plug in realistic parameters and the bound is too large to
  mean anything.
- Swallowed constants: O and Ω hide constants large enough to affect
  applicability.
- Setting far from practice: iid, bounded, Lipschitz, smooth, convex
  assumptions that fail in the real scenario.
- Dependence on unstated prior results: citing [X] under a setting that does
  not match.
- Proof sketches that skip the key step: "the rest follows by a standard
  argument".
- Theorem scope narrower than the abstract: the abstract says "any neural
  network", the theorem covers two-layer linear networks.
- Incomparable lower and upper bounds: they look tight but measure different
  objects.
- Experiments decoupled from the theory: the numerical setting does not match
  the proven setting.

The note must: state the problem setting, definitions, and assumptions;
translate the theorem into plain language; separate the paper's conclusion
from whether the proof is rigorous; make the scope, the strong assumptions,
and the limits explicit.

## Survey and review

Recognize it by: survey, review, tutorial, overview, taxonomy, benchmarking
review; the paper organizes existing work rather than adding a new method or
result.

Read for:
- what is surveyed and what is deliberately left out;
- how the literature is organized, and whether the taxonomy is clear;
- which representative directions are covered;
- the trends, consensus, and points of disagreement the authors extract;
- whether the open problems carry information;
- the survey's own boundaries and blind spots.

Boundary: this is reading one survey as a paper. Report and judge the authors'
taxonomy; do not replace it with a literature search of your own.

Common traps:
- Selective citation: only the work that supports one storyline.
- Author bias: the authors' own and collaborators' work over-weighted.
- Over-tidy taxonomy: overlapping work forced into mutually exclusive boxes.
- Unstated coverage window: no search cutoff date.
- Representative confused with important: selection by citation count or
  impression.
- Open problems as slogans: no concrete setup and no way to evaluate progress.
- Geographic, language, or community blind spots: only the English-language
  community or a few venues.
- Stale benchmark tables: already superseded by the time of writing.
- Discussion detached from the body: not actually derived from the taxonomy.

The note must: make the scope clear; explain the taxonomy rather than list
papers; separate the survey authors' classification from your own reading;
point out the coverage boundary, the blind spots, and the quality of the open
problems.

## Benchmark and dataset

Recognize it by: the core contribution is a new dataset, benchmark, evaluation
protocol, annotation schema, or leaderboard. Signals: "we introduce a
benchmark", "we introduce a dataset".

Read for:
- which capability the benchmark is meant to measure;
- where the data comes from, how it was collected, how it was filtered;
- the annotation process, annotator background, and agreement measures;
- data scale, the dimensions it covers, and the split design;
- whether the baselines are strong enough to make the leaderboard meaningful;
- known biases, the license, and ethical or privacy risks.

In the method walkthrough, show how a real item gets its label, split, and
score. Check the documented data source, license, and annotation terms when
discussing coverage or reuse.

Figures and tables:
- The pipeline figure: raw data → filtering → annotation → splits, and what is
  discarded at each step.
- Statistics tables: sample counts and the distribution over classes,
  languages, domains, and lengths; is coverage balanced.
- Agreement tables: IAA, Cohen's κ, Krippendorff's α.
- Baseline tables: existing model scores, whether the gap is reasonable,
  whether a human, random, or chance baseline is present.
- Example cases: difficulty, annotation quality, and whether shortcuts are
  visible.

Common traps:
- Test-set contamination: public web data that LLM pre-training has likely
  seen.
- Agreement unreported or low: IAA missing or below the usual threshold.
- Sampling bias: a single source, so generalization claims do not hold.
- Weak baselines: only older or smaller models compared.
- Metric and capability mismatch: the metric does not reach the capability
  claimed.
- License and privacy gaps: human-generated content without stated consent or
  compensation.
- Split leakage: near-duplicates between dev or test and train.
- Uncontrolled difficulty: only the favorable split reported.
- Shortcuts unscreened: solvable from surface features.

The note must: state the task definition and evaluation protocol; describe
the annotation process, agreement, and quality control; name the license,
ethical, and privacy issues; give an honest judgment on baseline strength and
contamination risk.

## Empirical study

Recognize it by: no new method and no new theorem; a large-scale empirical
analysis of existing methods or models. Typical forms: scaling laws, behavior
analysis, robustness evaluation, cross-task comparison, reproducibility study.
Signals: "empirical study", "large-scale analysis", "we investigate".

Read for:
- the specific research questions being asked;
- which models, methods, and dimensions are studied;
- which variables are controlled and which are varied;
- the observed phenomena and the authors' explanations of them;
- the logical gaps between phenomenon and explanation;
- what follow-up work the empirical conclusions can actually guide.

Boundary: do not read an observed correlation as a proven cause. Whether the
scale of the study is large enough to justify the word "empirical" is the
easiest place to be misled.

Figures and tables:
- The main curves: scaling or training curves; check the x-axis range, whether
  the y-axis is logarithmic, whether error bars are present.
- Cross-model and cross-task tables: look for consistent signals and anomalous
  cells.
- Breakdown plots: sliced by subset or dimension; does the phenomenon hold in
  every slice.
- Failure modes and counterexamples: did the authors actively look for them.
- Appendix sensitivity analyses: does the phenomenon survive a change of seed,
  prompt, or temperature.

Common traps:
- Sample too small: three models or one seed, with a general conclusion.
- Uncontrolled confounders: N variables changed at once, the effect assigned
  to one.
- Correlation to causation: A and B co-vary, so A causes B.
- Cherry-picked dimensions: only the axes with an interesting trend reported.
- Phenomenon and explanation disconnected: the observation is a correlation,
  the explanation jumps to a mechanism, nothing in between.
- Over-extrapolated scaling: experiments up to 7B, conclusions to 70B or 700B.
- Prompt or configuration sensitivity: the effect vanishes with a different
  prompt and no sensitivity analysis was run.
- Drifting baselines: API or model versions that cannot be reproduced.
- Missing statistics: means without variance or significance.

The note must: list the research questions separately; state the experimental
dimensions and controlled variables; separate the observed phenomena from the
authors' explanations; give an honest assessment of sample size, statistical
strength, and reproducibility.
