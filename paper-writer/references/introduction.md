# Introduction

The reader should reach the end knowing why this question matters, where
existing work leaves it open, and what this paper delivers. Read the author's
question, method or argument, nearest references, and available results. Use
the Abstract to identify the headline claim and the Conclusion to check that
the opening question is actually answered.

## Choose what carries the argument

| Paper type | Where to spend space |
|---|---|
| Technique | Introduce the established task briefly. Show the precise failure or constraint, why an obvious approach falls short, and how the key design choice addresses it. |
| New problem or setting | Give the formulation room. Distinguish the objects, assumptions, and success criterion from the closest existing setting. The method shows how the question can be studied. |
| Benchmark or evaluation | Open on the capability or distinction that current evaluations cannot resolve according to the sources. State the research questions, what makes a measurement informative, and how construction and scoring expose that distinction. Name a companion model only if the paper actually supplies one. |
| Other empirical, interpretive, or theoretical study | Open on a documented observation, puzzle, or disagreement. Situate it, pose the research question or thesis, explain how the data, sources, or argument address it, and state the contribution at the level the materials support. |

For a mixed paper, foreground the contribution the manuscript has the strongest
evidence for. A benchmark Introduction and a non-STEM Introduction can both be
written directly from this guide.

## Build a technical Introduction

Use these six moves to plan the argument. They often make six paragraphs in a
full technical Introduction. Combine or expand moves to fit a short request,
the author's material, or the venue. Write connected prose by default.

1. **Task and motivation.** Introduce what a researcher or practitioner needs
   to accomplish. If the author supplied a real case, show the input, expected
   behavior, and documented difficulty. An abstract task description is enough
   when no concrete case is available.
2. **Gap in prior work.** Select the one or two differences that make the
   research question necessary. For each, identify the closest approach, the
   relevant condition, and what its source establishes. Keep broader coverage
   for Related Work.
3. **Problem and goal.** Formulate one question or objective under the relevant
   constraints. In a technique paper this can be a short bridge. In a new
   setting the formulation can be the central contribution.
4. **Challenges.** Explain why the tempting direct solution is inadequate.
   Trace each genuine obstacle to a limitation or constraint already
   introduced. A challenge is useful when it makes a later choice intelligible.
5. **Approach.** Give the key idea and show how its choices address those
   obstacles. A single design may address several. Return to the supplied
   running example if it helps the reader see how the design operates. Put
   implementation details in Methods.
6. **Contributions.** Name the formulation, design, resource, argument, or
   finding actually delivered. Trace each promise internally to a section,
   artifact, or comparison. Use a section number only if it exists. Preview a
   verified result when the argument or venue needs it. The Abstract carries
   the headline comparison and Experiments carries the complete evidence.

For a benchmark, adapt the middle of the sequence to the measurement problem.
Connect a gap to a research question, the question to a design requirement,
and the requirement to a construction or scoring choice. The evaluation can
characterize a capability even when the paper proposes no new algorithm.

## Running examples and contributions

A useful running example exposes the exact failure that motivates the paper.
Reuse the same author-supplied instance when explaining the approach. If a
matching outcome was measured, it can reappear as a case study. A proposed
solution never supplies evidence that the case was solved.

Before delivery, check that the question leads to the contributions and that
the body delivers each one. Tie a design contribution to the actual design,
a resource contribution to its specified contents or release status, and a
performance contribution to the measured comparison. A promise to release
data is prospective until release is confirmed.

## Explicit outline or restructuring request

For an outline, give the paper type and the reason for the emphasis, then each
proposed paragraph's purpose, concrete material and any material gap. End with
the unresolved links among question, challenges, choices, and contributions
if any matter. For a restructuring request, use the author's existing claims
and sources and return the requested revised prose or outline. For a prose
request, keep all paragraph labels and planning checks out of the manuscript.

The [worked Introduction outlines](intro-examples/worked-examples.md) and
their three case analyses illustrate how to weight these moves. Use them for
structure. A manuscript claim still requires evidence from the author's
study or verified literature.
