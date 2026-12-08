# Six types of research ideas

Classify a candidate by the main claim the reader should believe. A paper can
make several contributions. Each example below illustrates one research
decision. A new candidate still needs a search for its own closest precedent.

## 1. Rethinking prior findings

Which established conclusion deserves a second look? Trace it to the original
comparison. Identify a variable that earlier studies allowed to vary together
with the factor of interest. Retest under a common task, budget, or metric
definition. Describe the result that would preserve the old conclusion and
the result that would restrict its scope. A useful first figure can be a
curve or comparison table that changes how the earlier results are read.

- Yue et al. compare base and RLVR-trained models on the same problems across
  sampling budgets. In the settings tested, RLVR does better at small k and
  the base model covers more problems at large k. Their comparison separates
  a more reliable first answer from broader coverage at the tested budgets.
  [Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model? · NeurIPS 2025 Oral](https://neurips.cc/virtual/2025/loc/san-diego/oral/119945)
- Ni et al. ask whether arbitrary generation order in diffusion language
  models leads to more solutions in practice. Comparing orders shows how a
  flexible policy can skip high-uncertainty tokens important for exploration.
  Their fixed-order RL rollout in JustGRPO follows from that finding.
  [The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models · ICML 2026](https://proceedings.mlr.press/v306/ni26e.html) · [Authors' oral announcement](https://github.com/LeapLabTHU/JustGRPO)

## 2. Phenomenon discovery

What regularity do you expect, and where should it weaken or disappear? Start
from an observation or a plausible hunch. Specify the behavior, unit of
comparison, expected direction, and boundary conditions. Sketch the first
plot in words, including what varies along the horizontal axis, what the
vertical axis measures, and which comparison should behave differently. Hold
a plausible confound fixed. A repeatable pattern and its boundaries can
constitute the entire contribution.

- Artificial Hivemind repeatedly samples answers to open-ended queries. It
  measures similarity across responses from the same model and across
  responses from different models. These two comparisons turn a broad
  impression of sameness into observable behaviors on a defined query set.
  [Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond) · NeurIPS 2025 Datasets and Benchmarks Oral](https://neurips.cc/virtual/2025/loc/san-diego/oral/121422)

## 3. Mechanistic explanation

What process could generate an observed behavior? Establish what reproduces
and under which conditions. Identify a particular step, show how its effects
could propagate, and derive a prediction beyond the original observation.
Choose evidence that distinguishes the proposed account from a credible
alternative. A targeted intervention, an intermediate observable changing
in a predicted sequence, or a derivation tested on a new condition can do
this. Give an outcome that would weaken the account. If the behavior is
itself conjectural, start by trying to reproduce it.

- Qiu and Yao trace loss explosions in low-precision Flash Attention training
  to the interaction between similar low-rank attention representations and
  biased rounding errors that accumulate in gradient updates. A small change
  targeting the rounding bias stabilizes training in the tested settings.
  The proposed process identifies where to intervene and what should change.
  [Why Low-Precision Transformer Training Fails: An Analysis on Flash Attention · ICLR 2026 Oral](https://iclr.cc/virtual/2026/oral/10011904)

## 4. Method improvement

Where exactly does the existing method lose performance or waste resources?
Follow one input through the baseline and the proposed method. Show where
their operations diverge, what signal is available at that moment, and how
the change addresses the bottleneck. Carry forward an established benchmark.
Verify its task or split, evaluation protocol, primary metric, and a strong
baseline. Compare quality at matched resources or resources at comparable
quality. Use a minimal comparator or ablation to isolate the key operation
from extra sampling, data, or compute. A pilot can probe the signal before a
full benchmark run. If a necessary benchmark, protocol, or baseline is still
unverified, present the proposal as a lead and name the missing check.

- DAPO, from ByteDance Seed, Tsinghua and collaborators, illustrates a change
  at a specific training step. Under binary rewards, a prompt whose sampled
  answers are all correct or all wrong has zero within-group relative
  advantage. Dynamic sampling filters those groups and refills the batch
  with mixed-outcome groups. The full recipe is evaluated on AIME 2024.
  Attributing a gain to dynamic sampling requires its own comparison and
  accounting for sampling cost. [DAPO: An Open-Source LLM Reinforcement Learning System at Scale, §3.2 and Figure 6](https://arxiv.org/html/2503.14476#S3.SS2) · [NeurIPS 2025 main-conference poster](https://neurips.cc/virtual/2025/poster/120129)
- LoongRL trains on long-context examples constructed from short multi-hop
  questions. The model must follow a KeyChain to recover the actual question
  before retrieving facts and answering it. The authors train at 16K,
  compare on established evaluations including LongBench v1 multi-hop QA,
  and test transfer to longer contexts. [LoongRL: Reinforcement Learning for Advanced Reasoning over Long Contexts · ICLR 2026 Oral](https://iclr.cc/virtual/2026/oral/10007440) · [Authors' benchmark slide](https://iclr.cc/media/iclr-2026/Slides/10007440.pdf#page=3)

## 5. New tasks and settings

Which real constraint changes what counts as a correct solution? Give one
complete task instance. Specify the input, information available at decision
time, permitted actions or output, and success condition. Put an existing
strategy into both settings and show where a formerly reasonable action
fails under the new constraint. A small executable instance with a known
successful trajectory can establish that the distinction matters.

- Gaia2 includes a task where the agent monitors messages from colleagues
  during a three-minute window and orders a cab. The environment clock keeps
  running while the agent reasons. A booking that would satisfy a static
  checklist can fail when submitted too late. [Gaia2: Benchmarking LLM Agents on Dynamic and Asynchronous Environments · ICLR 2026 Oral](https://iclr.cc/virtual/2026/oral/10011092) · [Time scenario in Appendix B.1.2](https://arxiv.org/html/2602.11964)

## 6. Evaluation and measurement

Which meaningful behaviors does an existing score conflate? Specify the
measurement unit and how to establish the correct outcome. Options include
a minimal pair that differs in one relevant detail or repeated trials of
the same goal across environments. Say whether the correct judgment should
flip or remain invariant. Show how the old score can miss the distinction
and how the proposed protocol captures it. Check the scorer against a known
correct trajectory, an equivalent answer, or human adjudication. If the
task definition itself changes, consider whether the central contribution
belongs under new tasks and settings.

- OpenApps keeps a user's goal fixed across changes in app content or
  appearance and measures success separately across app versions. This
  exposes sensitivity to the environment that a fixed-version average misses.
  [OpenApps: Simulating Environment Variations to Measure UI Agent Reliability · ICLR 2026 Oral](https://iclr.cc/virtual/2026/oral/10008477)
- AgentAbstain pairs a task where acting is appropriate with a near-identical
  task where a changed condition calls for abstention or clarification. A
  pair scores only if both decisions are correct. That tests whether an
  agent responds to the condition that changes the correct action.
  [AgentAbstain: Do LLM Agents Know When Not to Act? · NeurIPS 2026 Evaluations and Datasets Oral](https://agentabstain.github.io/)

## Worked example of making an inference

Figure 8 of Gaia2 compares ordinary execution and execution with generation
latency removed on the same time-sensitive tasks. Removing latency improves
the success rate for all models tested. This suggests a further question.
How much does additional reasoning improve the chosen action, and how much
does later submission cost? Those separate effects are the proposed inquiry.
[Gaia2 §5.2 and Figure 8](https://arxiv.org/html/2602.11964#S5.SS2)

Start with scenarios containing one decisive submission. Replay the same
environment snapshot and external event timeline, holding the information
available at decision time fixed. In A, submit the short-reasoning action
immediately. In B, submit that identical action at the longer reasoning
time. In C, submit the long-reasoning action at the same time as B. Compare
A with B on timely task success to estimate the cost of delay. Compare B
with C on action correctness scored separately from timing, so two timeouts
still reveal whether the better action was selected. If more reasoning
helps action choice, look for deadlines where this benefit pays for the
delay. If the only detectable difference is delay, study when to submit
early.
