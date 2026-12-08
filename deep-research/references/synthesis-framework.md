# Synthesis framework

## Table of contents

1. The three-step flow (extraction, lens and branches, serial synthesis)
2. Branch rhythm
3. Weaving: in-sentence cross-comparison
4. Table design
5. Presenting contradictions
6. The per-section skeleton
7. From branches to the tail

## The three-step flow

Start only after the reader approves the framework. The corpus contains only
papers that passed the [eligibility and citation checks](citation-protocol.md).

### Step 1: extraction

From each eligible paper, extract four things that bear on the research brief:

- **Core finding**: one or two sentences.
- **Method signature**: what method, and how it differs from the others.
- **Conditions**: under what conditions the finding holds; known limits.
- **Relations**: whom it supports, challenges, or extends.

Irrelevant papers are dropped whole at this step.

### Step 2: the lens, then the branches

Cluster by **research-question dimension or method school**, never by
paper. Test the reader-approved **unifying lens** against these clusters:
the process, lifecycle, state transition, or tension axis along which they
line up. A lens holds when:

- every cluster sits at a stage of it, and the stages have an order;
- the order tells the field's story (first framing, the correction, the
  current frontier), so the branch sequence reads as an argument rather
  than a list;
- it can be stated in one line, and usually formalized (a transition chain,
  a conditional probability, a policy); the formalization names what varies
  and what is held fixed;
- the naive framing it replaces can be stated too, together with the corpus
  observations the naive framing cannot account for.

If many eligible works cannot be placed, revise the lens and return the
changed framework for reader approval before continuing. Do not discard
eligible counter-evidence to preserve the outline. Works that challenge the
lens itself are the most informative; discuss them explicitly.

Mark each branch with:

- **Stage**: where on the lens it sits, and which RQ dimension it serves.
- **Logical role**: what this branch establishes, what it inherits from the
  preceding section, and why the next section follows. Apply this test to
  substantive sub-sections too; merge or remove headings with no distinct
  role. A chronological or topic ordering needs an explanatory link.
- **Opening roadmap**: the immediate child headings in order, the question
  each answers, and why they belong together. Reuse the same core heading
  terms in the opening, including when English headings frame Chinese prose.
- **Presentation**: paragraph (dense synthesis of several works), paradigm
  table (routes compared on mechanism / strength / problem), or paper table
  (three or more comparable works).
- **Assigned works**: which papers this branch may cite; printed later in
  its sub-sections' References lists.

Overlap rules (these replace exclusivity as the organizing requirement):

- Branches may overlap. A work that belongs to two branches is discussed in
  the one where a reader would look for it and cross-referenced from the
  other.
- Overlaps are named in the text. A growing overlap between two branches is
  a finding and is reported in the synthesis section ("the boundary between
  X and Y is dissolving because...").
- A stage with fewer than three eligible, verified works is a coverage gap,
  not automatically a research gap. State whether the cause is sparse
  literature, incomplete retrieval, or eligibility exclusions. Open it with
  that limitation, or obtain approval to merge branches. Never pad it with
  excluded works.

### Step 3: serial section synthesis

Write section by section in lens order. Each section's input is the brief,
the works assigned to that section, and the sections already written.
Serial, not parallel: parallel drafting produces duplication, style drift,
and missing transitions. Write each parent opening from its planned child
headings, then check it against the sections actually written. If a child is
renamed, moved, merged, or dropped, update the roadmap. Structural changes
still follow the reader-approval rule; wording alignment alone does not
require another confirmation.

Constraint inherited from step 2: each section cites only its assigned
works. Writing from "whatever I remember of the pool" is how citations
drift. The local References list after each sub-section's closing synthesis
makes this constraint visible.

## Branch rhythm

Every branch follows the same rhythm, so a reader who has read one knows
how to read the rest:

1. **Placement and roadmap**: locate the branch on the lens and state the
   shared problem. Introduce its immediate child questions in their actual
   order, using their heading terms, then explain the progression, dependency,
   or complementary relationship. Use a short heading-term/question list or
   clear prose, not a table of contents without reasoning. Repeat this at
   nested parent sections and in the tail when they have substantive children.
   Do not preview every descendant, References, or closing judgment block;
   do not invent children or a three-part progression to fit the pattern.
   Leaf sections and individual paragraphs need no roadmap.
2. **Progression**: sub-sections ordered by paradigm, not by paper: the
   framing that opened the direction, the correction that followed, the
   current frontier. Sub-section titles name the stage or the move, such as
   "From Accuracy to Consistency". English titles are allowed throughout,
   including with Chinese body text; a Chinese subtitle is not required.
3. **The shift**: when the branch has moved, say from where to where in a
   two-line blockquote (过去 / 现在, or question → question). At most one
   shift block per branch; this limit does not cover paper-explanation blocks.
4. **Judgment block**: a `###` heading closing the branch, named for what
   it does: Remaining Questions, Key Takeaway, Research Trends, or Assessment.
   Chinese equivalents are optional. Pick the one that fits; one per branch
   is the minimum. The trend map and candidate directions are later mined
   from these blocks.
5. **References**: after each literature sub-section's closing synthesis,
   append `#### References` with compact author/title/linked venue/code entries
   for its assigned works. Detailed eligibility checks stay internal.

Parent openings orient the reader to child questions; leaf openings compare
the relevant evidence. Keep these roles distinct. The roadmap does not replace
the paper TL;DRs or pre-empt the evidence-driven closing judgment. See the
[section opening rules](output-structure.md#section-openings-follow-their-child-headings).

Within each literature sub-section, the default rhythm is:

1. **Compare**: introduce the common question and explain how the selected
   works agree, differ, or advance it. Name the comparison axes explicitly.
2. **Explain each key paper in a titled TL;DR.** Write a blockquote a reader
   could use on its own to explain the paper to a colleague. Identify the
   problem and why it matters. Explain the intuition and the concrete change
   or study design. Describe the evaluation conditions, the central result,
   and what it supports. Three or four sentences usually suffice. Add detail
   when the setup or the finding needs it, and use your own words.
3. **Synthesize and transition**: outside the blocks, state what these works
   jointly support, which limitation remains, and why the next section is
   needed. This should add to the opening comparison, not repeat it.
4. **References**: collect all papers discussed in the prose, blocks, and
   tables in one local list after the transition, never inside a quote.

Explain the representative works needed for the argument, not every retrieved
paper in an equally long block. Each included TL;DR must be understandable
without its surrounding comparison: name the motivating gap, distinguish the
actual mechanism, and say what the experiments or analysis found. Use one or
two verified quantitative results when they clarify the contribution, with
task/baseline/metric context; otherwise give a concrete qualitative result.
Verify these details against the relevant passage in the paper. If substantive
reading notes are available, preserve the details that the source supports.

Keep qualifications essential to a result next to it. Put broader limits,
cross-paper judgments, and unsupported extensions mainly in the surrounding
synthesis so they do not displace the explanation of the work itself. Use the
paper's short title as the block heading. The blockquote visually separates
your summary from the synthesis. Use a comparison table when three or more
methods share dimensions. Follow the [report structure](output-structure.md)
for the complete layout and link format.

## Weaving: in-sentence cross-comparison

This is the measurable difference between a survey and a search-result
summary. Human-written surveys compare several works inside one sentence;
naive generation summarizes papers one at a time in isolation.

**Anti-pattern (serial listing)**:

> Smith et al. (2024) proposed method A for task X and achieved 85 percent
> accuracy. Lee et al. (2025) proposed method B for task X and achieved 87
> percent.

**Pattern (in-sentence comparison)**:

> **Paper A** and **Paper B** both target task X. A relies on retrieval
> augmentation, while B uses in-context learning. Their comparison separates
> access to evidence from the cost of using it. **Paper C** tests transfer to
> task Y, adding a generalization dimension that the first two leave open.

**Operating rule**: each multi-paper thematic sub-section contains an explicit
cross-paper comparison in its surrounding synthesis prose. The individual
paper blocks may each discuss only one work. Do not force two citations into
every paragraph; do not let a string of blocks replace the joint analysis.
If screening leaves only one eligible work, state the evidence limit instead
of inventing a comparison. The example above is schematic, not factual data.

## Table design

Three table kinds, in order of preference:

**Paradigm table**: rows are routes or paradigms (continual pre-training,
fine-tuning, editing, externalization); columns are mechanism, strength,
main problem. Use it when the branch compares approaches; it is the table
readers remember.

**Paper table**: rows are works; columns are comparison dimensions (method
trait, strength, limitation, metric), never paper attributes. Required when
three or more works in a branch compare on the same dimensions. Five method
names in one sentence with no table behind them is the signal that this
table is missing.

**Isomorphism table**: two columns mapping one branch's concepts onto
another's (memorization ↔ memory writing; editing ↔ memory update). Belongs
in the synthesis section when two branches turn out to be the same problem
in different clothing.

For all three:

- **The caption states the conclusion** ("retrieval methods lead on recall
  but cost 3-5x the latency of end-to-end methods").
- Missing information reads "not reported"; cells are never left blank and
  never filled with invented numbers.
- Drop sparse columns (a dimension only one or two rows report does not
  deserve a column).

## Presenting contradictions

Contradictions between works are among the most valuable content a survey
has. **Do not average them away.**

When A finds X effective and B finds X ineffective:

1. Present both findings plainly.
2. Analyze the condition differences (dataset, metric, setting, sample
   size).
3. If a judgment is possible, give the lean ("under condition Z, B's
   evidence is stronger").
4. If not, say so: "current evidence does not decide this; a test under W
   would".

Never: write "this is debated" and move on; average the two; cite only the
side that fits the narrative.

A recurring and valuable form: a measured effect that later work splits
into a real effect and an evaluation artifact. Present the split as such
(what part survives the better measurement, what part does not); it is
often the branch's most useful finding.

## The per-section skeleton (run before writing every section)

1. **Placement**: where on the lens, and which RQ dimension.
2. **Claim**: what do these works, taken together, tell us? Not "what does
   this section cover".
3. **Strongest supporting evidence**: which works, and does independent
   convergence exist?
4. **Counter-evidence or qualifications**: which works contradict or bound
   the claim?
5. **Condition differences**: what explains the disagreement?
6. **The shift**: from what framing to what framing did these works move
   the field? This becomes the subtitle and, if marked, the blockquote.
7. **Judgment block**: which named block closes the section, and what does
   it say in one sentence?
8. **Cross-section links**: what does this section support or challenge
   elsewhere? What does it inherit from the previous section, and why does
   the next follow? Which overlaps must be named?
9. **Parent opening** (when child sections exist): does it name the actual
   child topics in order, state each question, and explain their relationship?
   Is this local to the current level, without repeating its parent's roadmap?

This detailed drafting checklist is internal; the reader has already approved
the compact chapter map from Step 0. The opening roadmap is reader-facing
prose, not a dump of this checklist. Self-check afterwards:
delete the citations mentally; if what remains is still an argued judgment
rather than a list of facts, the section is sound.

## From branches to the tail

The tail sections are derived from the body, never invented alongside it:

- **Cross-branch synthesis** sub-headings are the claims that recur across
  two or more judgment blocks, stated as sentences.
- **Open problems** come from genuine unresolved questions in thin stages,
  questions left open in judgment blocks, and tensions between one branch's
  conclusion and another's premise. Each gets three to five concrete
  sub-questions. A stage thinned only by code/acceptance exclusions does not
  establish an open problem.
- **Trend map** rows are the branches (merged or split where the field
  clusters differently); the judgment column restates each branch's
  judgment block in one phrase; the ratings follow the judgment, not the
  reverse.
- **Reading route** selects from the local References lists: Tier 0 is the
  works the progression sub-sections opened with, in order; later tiers
  follow the branches. A work in no References list cannot appear in the route.
- **Candidate research directions** are the open problems that bridge two
  or more branches, ranked by depth and remaining room; 桥接 names the
  branches.
- **Unused candidates** remain in the internal research record. Only works
  that support the narrative enter the body and its local References; do not
  add supplementary lists to display the rest of the search pool.
