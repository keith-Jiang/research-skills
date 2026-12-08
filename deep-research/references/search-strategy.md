# Search strategy

## Before full scouting

Obtain explicit approval of the framework in
[Step 0](../SKILL.md#step-0-propose-the-framework-and-wait-for-approval). Before
approval, only a limited preliminary search supports the proposed logic.
After approval, give every search perspective the approved RQs, chapter map,
search date T, and [paper eligibility rules](citation-protocol.md).

## Screen before synthesis

Discover broadly, then screen each candidate using its first public release:
at most six months may lack code; more than six months needs verified code;
more than twelve months also needs verified conference or journal acceptance.
The windows are cumulative. Use the [date convention](citation-protocol.md#date-convention)
for calendar cutoffs. Deduplicate preprint and published versions as one work.

For older candidates, search the exact title plus code/repository terms and
check the paper or author page for the implementation. Separately resolve
acceptance through proceedings, journal records, or an accepted decision.
No required evidence found means exclusion, not presumed availability.
Return eligibility evidence with each candidate, and keep failed candidates
only in the internal screening record. Do not lower the thresholds to fill a
branch or a historical tier.

## Keyword construction

Keywords are constructed systematically, not free-associated. Patterns:

**Pattern 1: core method x application domain**
- "retrieval augmented generation" + "question answering"
- "CRISPR base editing" + "clinical trial"

**Pattern 2: core mechanism x target task**
- "chain of thought" + "scientific reasoning"

**Pattern 3: field + survey / benchmark / meta-analysis**
- "LLM agent survey 2025 2026"
- "social media adolescent mental health meta-analysis"

**Pattern 4: key researcher x direction** (when the brief names specific
researchers)
- "Haidt social media adolescent"
- "Orben screen time well-being"

**Pattern 5: citation network of known papers**
- extract key terms from already-found core papers; search what they cite
  and what cites them

Try at least one round per pattern. In multi-perspective search, each
perspective uses one or two patterns; three to five perspectives at about
two rounds each sets the floor, with no ceiling: coverage decides.

## Blind-spot discovery

After the second round, run a blind-spot check:

1. **Coverage**: does every sub-direction of the brief have three or more
   eligible, verified works? Distinguish a search miss from a shortage caused
   by the code/acceptance filters.
2. **School check**: is any method school entirely absent?
3. **Citation-chain check**: have high-frequency cited works been found and
   screened? Eligible works belong in the corpus; ineligible ones stay out
   even when they are canonical.
4. **Discard check**: do the "found but not planned for use" results point
   to an uncovered sub-direction? Do not throw them away; they are the
   blind-spot clues.
5. **Recency check**: anything important from the last year? All-old results
   usually mean the keywords missed the current wave.
6. **Entry-survey check**: have existing surveys been found and screened?
   Eligible surveys inform the angle comparison and are cited in the relevant
   body section when needed. Others can guide discovery internally. If none
   qualify, state the comparison limit; do not create a separate survey list
   or relax eligibility to populate one.

## Adjusting by discipline

Literature distributes differently across fields:

- **CS / AI**: search arXiv for recent work, but include arXiv-only papers
  only within the twelve-month window, with code required after six months.
- **Biomedicine**: clinical journals matter; search "clinical trial" plus
  the disease name; note trial phase.
- **Social science**: search effect sizes and designs (RCT, DID, IV)
  alongside the topic.
- **Cross-disciplinary topics**: search each discipline separately, then
  merge; a single discipline's keywords will not surface the others.

These adjustments change discovery and evidence interpretation, not the
eligibility rules. No discipline-specific exemption waives code or acceptance.
