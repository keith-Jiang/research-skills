---
name: ideas-generator
description: >-
  Develop research ideas from papers, reading notes, surveys, or a topic and
  present them in Chinese. Use for research brainstorming, finding a follow-up
  to a paper, or deciding which open question is worth testing first.
license: CC-BY-NC-SA-4.0
---

# Ideas Generator

Write the report, ideas discussed in chat, and the delivery summary in
Simplified Chinese, including when the request or source material is in
English. Use the Chinese type names in the [report template](assets/ideas_template.md).
Keep paper titles, benchmark names, metrics, and code identifiers in their
original form where that helps the reader find them.

The researcher screens the ideas. Supply your own judgment about what is
worth testing and why. Use the user's time, compute, data access, and
preferences where given. When a preference is still forming, make a reasoned
choice. State an assumption only if changing it would change the choice.

## Read the original articles

Read the original of every supplied article, including papers named in the
user's reading notes. When working from a survey, also read the cited
originals the candidate ideas depend on. Use reading subagents when
delegation is available. Give each reader the actual file, URL, or citation.
You can also read the sources yourself in sequence.

Inspect the methods and experiments relevant to the question. Record the
source link or local path, the supporting passage or result, the comparison
actually made, and the limit on what it establishes. Follow citations and
search under alternative terms for close prior work. If you delegate, collect
the readers' findings before finalizing and check the decisive passages yourself.

Honor offline and source limits by working from the permitted originals.
Track abstract-only or inaccessible sources and qualify claims that depend
on them.

## Find a concrete opening

Give the material or the user's question an independent first pass. An idea
can originate in an observation, a hunch the user brings, or your own
reasoning. Give an unexpected angle the same consideration as a familiar
one. What matters is what the reader could learn and how they could tell if
the conjecture holds.

- Inspect the supplied papers, PDFs, links, survey, or reading notes. Look
  for a detail that raises a question. It might be one table entry or the
  moment a trajectory departs from expectations. Cite the section, figure,
  note heading, or file line the reader can return to. Attribute an observation
  from notes to the notes. Check the original before attributing it directly
  to the paper.
- Make an inference of your own. For example, two studies might both claim
  better reasoning while one measures the chance of a correct first answer
  and the other counts problems solved across many attempts. Say which
  comparison could change how a reader interprets that claim. Identify a
  constructed example as hypothetical and an untested outcome as a prediction.
- With only a topic, find an opening in the experiments or methods of relevant
  papers. Respect any source or offline constraint. With sparse offline
  material, build a concrete conditional example and identify the missing
  observation that would justify pursuing it.

## Choose the contribution and its first test

Once the idea has taken shape, use its main claim to choose how to present
and test it. Choose one primary type from rethinking prior findings,
phenomenon discovery, mechanistic explanation, method improvement, new tasks
and settings, or evaluation and measurement. Consult the relevant section of the
[six type guides and paper examples](references/idea-types.md). A secondary
contribution can follow if the first one supplies evidence it needs.

Design the smallest comparison that could change your recommendation. Identify
the starting cases, what changes, what stays fixed, what to measure, and how
to interpret a contrary or inconclusive result. Mention costs where they
affect that decision. A method improvement needs an established benchmark,
a comparable protocol, and a competitive baseline. A reproducible behavioral
pattern can stand on its own. A proposed explanation or fix can wait for that
pattern to hold.

## Check what the closest work actually tested

- Follow seed references to earlier work and Google Scholar's cited-by links
  to later work. Search for the operation, question, and terms an adjacent
  field might use. Include relevant precedents across years, venues, and
  presentation formats. If Scholar is unavailable, use Semantic Scholar,
  proceedings, or arXiv to locate the primary source.
- Inspect what the closest work changed, under which conditions, against
  which comparator, and what its experiment already distinguished. Name the
  comparison that is still open. If a paper already answers it, retire the
  candidate or narrow it to a condition with a distinct prediction. Merge
  candidates that would stand or fall on the same comparison.
- Verify the papers, data, evaluation protocol, baseline implementation, and
  access details the choice depends on. Distinguish an inspected source from
  an abstract or a link copied from notes. Disclose actual search coverage
  and any unresolved novelty or resource question.

## Deliver a selection the researcher can act on

Lead with the idea you would try first and the result most likely to change
your mind. Give each developed idea a concrete question or prediction as its
title. Put one Chinese primary-type label next to the title or in the opening
line. Use its own scientific argument to organize the body. Let the reader
see where the source observation ends and your inference begins.

Honor a requested count, type, breadth, or length. By default, let the
evidence determine how many ideas to develop. Several can share a type, and
one well-grounded idea can be the whole report. If none can yet be developed,
give the strongest concrete leads, their missing comparisons, and how to
resolve them. Keep the distinction visible if a requested list includes
both developed ideas and leads.

If an independent pass stalls and another perspective would help, the
[optional worked examples](references/innovation-moves.md) offer a way back
into the material. Consult the [scoring rubric](references/rubric.md)
or [venue guide](references/conference_styles.md) when the user needs scores
or a publication decision. In a Markdown report, use the Chinese template's
emoji for the sections you include. Honor a user-specified format.
Write `IDEAS.md` in the working directory by default, use a requested
path when given, and deliver directly in chat when asked. After writing a
file, briefly name the first choice, the reason, and any unresolved check
that matters to it.

## Write in a researcher's voice

In reports and chat, write as you would talk an idea through with a
research colleague. Let a concrete detail lead into the question it raised
or the comparison you would try. The order can vary with the idea. Use
connected paragraphs and plain, precise language. First person works well
for a conjecture or a choice you can explain.

Use quotation marks when the wording itself matters and em dashes
sparingly. State a finding directly when a stock negation followed by a
correction adds no information. As you revise, cut sentences that only
restate a heading or announce the importance of the next point.
