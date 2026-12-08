# AI-tone guardrails and inflated-claim wordlist

Scan against these lists when removing AI flavor or calibrating claim strength.
For hard bans, rewrite each hit unless a listed exemption applies.
For the other lists, a hit does not automatically mean "delete". It means stop and
ask whether the word carries information or merely performs depth.

## Hard bans

These hard bans apply to generated and polished prose, even when the author's
own draft uses them. Code, math, and verbatim quotations are exempt.

### Punctuation

- **Em-dash as a connector or a parenthetical.** Use a comma with a subordinate
  clause, a colon, or a period. This also holds for Chinese output (——).
  - Bad: "... closes the research loop — from literature analysis to deployment."
  - Good: "... closes the research loop, covering literature analysis, hypothesis
    generation, simulation, validation, and deployment."
  - Bad: "This approach — though simple — is highly effective."
  - Good: "Although simple, this approach is highly effective."
- **Semicolon joining two independent clauses.** Split into two sentences, or
  subordinate one clause. A grammatically correct semicolon is still a hit. The
  one allowed semicolon separates enumeration items that themselves contain
  commas, and even there a list is usually clearer. In Chinese output, "；"
  between parallel clauses is standard usage and stays.
  - Bad: "The encoder is frozen; only the adapter is trained."
  - Good: "The encoder is frozen. Only the adapter is trained."
  - Good: "With the encoder frozen, only the adapter is trained."

### Words and phrases

innovative, pioneering, revolutionary, transformative, superior, surpass, excel,
remarkable, unprecedented, breakthrough, achieves SOTA, general-purpose, is
capable of, notably, yet (as a connective), yielding, at its essence, rather than,
encompass, differentiate, reveal, underscore, exhibit superior capability, exceed,
pave the way for, highlight the potential of, profound challenges, stems from,
held out (and held-out), rigid, impede.

Rewrite directions:

| Banned | Write instead |
|---|---|
| rather than | Two sentences: state A, then state that B does not hold ("A rather than B" becomes "A. [Subject] does not B."). Drop B when the context already implies it. Keep "instead of" for a literal swap (use A instead of B), not as a stand-in |
| held out / held-out | Name the actual split: test set, unseen during training, reserved for evaluation |
| yet as a connective ("simple yet effective", "X, yet Y") | but, however, or two sentences. Temporal "not yet" is fine |
| reveal | show |
| differentiate | distinguish when the verb means “tell apart” |
| surpass, excel, exceed, superior, exhibit superior capability | The number and what it is compared against |
| is capable of / general-purpose | can / the scope the method actually covers |
| rigid / impede | The specific constraint (fixed, cannot handle X) / limit, slow down |
| highlight the potential of, pave the way for | Delete, or "suggests that X could ..." |
| profound challenges / stems from | Name the challenge / comes from, is caused by |
| innovative, pioneering, revolutionary, transformative, remarkable, unprecedented, breakthrough, achieves SOTA | Delete and let the result carry the weight |
| notably, underscore, encompass, yielding, at its essence | Plain words, or nothing |

Keep fixed technical terms such as rigid body and rigid registration. A flagged
verb can also name a precise operation. In “we differentiate the loss with
respect to the weights”, keep *differentiate* or use “we compute the gradient of
the loss with respect to the weights”. Confirm this use when reviewing checker
hits. The rule for held out applies to all data splits.

## Typical AI-tone signals

Scan item by item; rewrite on hit:

- **Grandiose framing**: stands as a testament, is a testament to, pivotal moment,
  evolving landscape, reflects a broader, setting the stage, marking a shift.
  Delete; replace with concrete facts.
- **Shallow -ing tails**: highlighting / underscoring / emphasizing / ensuring /
  reflecting / showcasing hung at the end of a sentence to fake depth. Expand into
  a real clause or delete.
- **Marketing adjectives**: boasts, vibrant, rich (figurative), profound, nestled,
  in the heart of, groundbreaking, breathtaking. Delete.
- **Vague attribution**: industry reports suggest, observers have cited, experts
  argue, with no source. Name the real source or delete.
- **High-frequency AI words**: delve, intricate, tapestry, testament, garner,
  pivotal, vibrant, leverage, empower (as marketing verbs). Replace with plain
  words. The words banned outright are listed under Hard bans.
- **Copula avoidance**: serves as / stands as / represents / boasts. Use is / are / has.
- **Negative parallelism, forced triads, fake ranges**: not only... but also...,
  it is not just... it is..., forcing three items, from X to Y when the two ends are
  not on one scale. State directly.
- **Synonym cycling**: the same object called three different names in one passage.
  Pick one name and keep it.
- **Hyphenated-pair pileup**: third-party, data-driven, end-to-end, real-time,
  cutting-edge stacked as decoration. Keep necessary terms, cut ornaments.
- **Fragmented headings**: a heading followed by one line that restates the heading.
  Delete or merge into prose.
- **Formatting noise**: mechanical bolding, Title Case headings, emoji, curly
  quotes. Em-dashes are covered under Hard bans.
- **Quote punctuation**: LLM output defaults to American style, with commas and
  periods inside the quotation marks. Use logical punctuation: the mark goes inside
  only when it belongs to the quoted material (`"data-centric AI", which`, not
  `"data-centric AI," which`).
- **Chat politeness**: Great question, I hope this helps, as of my last update,
  You are absolutely right. Delete.
- **Filler and over-hedging**: in order to (use to), due to the fact that (use
  because), could potentially possibly (use may), empty upbeat closers.
- **Defensive sentences**: a sentence whose only job is to fend off an objection
  ("We do not claim that...", "It should be noted that X is beyond our scope",
  "While some may argue...", "Admittedly, ...") and that does not advance the
  argument. Delete it. Scope qualifiers ("on this dataset"), limitations tied to a
  real source of uncertainty, and hedges matched to the evidence are information,
  so they stay. When one sentence mixes both, keep the fact and drop the defense.
  A concession to an imagined critic, or a bare assurance that a choice is fine,
  is part of the defense, not a fact to keep.

Scan the final text, including punctuation, and resolve each hard-ban hit by
rewriting it or confirming an exemption. Then ask "where does this passage still
read machine-written?", list the remaining signals, and rewrite so it does not.

Reminder: after stripping every signal, prose can turn clean but lifeless, with
uniform sentence length and no acknowledged complexity. The fix, still without
inventing facts or inflating claims: vary sentence length, carry weight with exact
facts instead of stacked adjectives, and state real trade-offs and limitations
plainly. Voice comes from precision and honesty, not from noise.

## Inflated-claim wordlist (soften or flag unless the data genuinely supports it)

Do not auto-generate high-risk claims such as "first", "only", "best". When the
author's own draft contains them, do not silently keep them either: soften, or flag
for the author to confirm the evidence.

**English**: extraordinary, exceptional, groundbreaking, new paradigm, best,
state-of-the-art, proves, conclusively, perfectly, first (without evidence).
Words banned outright are listed under Hard bans.

**Chinese**: 卓越、首次、唯一、最高、完美、碾压、遥遥领先、颠覆性、最优。

Safer replacement directions:

- prove: show / suggest, depending on evidence
- conclusively: delete, or "to our knowledge"
- best: among the strongest / performs competitively
- first: "to our knowledge, the first" (only when actually checked), or bound to
  the studied cohort or setting

Overclaim patterns to rewrite:

- "Comprehensive experiments", "extensive experiments", or "extensive analysis"
  written as a contribution. Experiments are expected. Say what they showed.
- "We solve X". Solving is a strong claim, and usually the paper improves X. Say
  that.
- "State-of-the-art" without the benchmark and the conditions. Add both, or drop
  the label.

The point is not to weaken every strong word. It is to make claim strength match
evidence strength. When the evidence is strong and the scope is stated, strong
verbs are correct.

## One-line summary

De-AI-toning and de-inflation are two faces of the same job: make the text honest.
No tone that carries zero information; no claim the evidence cannot carry. Edit the
expression, never the facts: do not invent data, experiments, or citations to prop
up a strong conclusion.
