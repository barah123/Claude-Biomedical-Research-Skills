---
name: verifying-citations
description: Use when auditing an existing draft's citations — checking that every `@citekey` or in-text citation actually supports the claim it's attached to. Trigger phrases "check the citations", "audit the references", "does this citation actually support this", "fact-check the draft". Do NOT use for inserting a new citation during drafting — use `grounded-citations`. Loaded automatically by `critic-loop`'s evidence critic.
---

# Verifying citations

> **Glossary:** unfamiliar with **PMID**, **DOI**, **RoB 2**, **ROBINS-I**?
> See [skills/_glossary.md](../_glossary.md).

## The rule

`grounded-citations` governs citations at *insertion* time. This skill
governs the same bar applied retroactively, to a draft that may have been
written over multiple sessions, edited by more than one contributor, or
carried claims forward from an earlier outline. Drift happens: a claim
gets generalized during editing ("associated with" becomes "causes"), a
citation gets copy-pasted onto an adjacent sentence, or a number gets
rounded past the point of accuracy.

## Escalation trigger: claim type, not confidence

Decide how hard to check based on what kind of claim it is, not on how
plausible it sounds:

- **Quoted text or a specific number** (effect size, β coefficient, exact
  percentage, p-value) — always requires the full text. An abstract-level
  paraphrase is not sufficient evidence that a quote or exact figure is
  accurate, regardless of how confident the surrounding prose reads.
- **A qualitative direction of effect** ("X was associated with higher
  Y") — abstract is usually sufficient, but confirm the abstract's own
  hedging matches the draft's hedging. A paper that reports a
  "non-significant trend" cited to support an unqualified claim is a
  misrepresentation even though the topic is correct.
- **A methodological or population claim** ("this cohort excluded preterm
  infants") — check the methods section specifically; this is exactly the
  kind of detail abstracts compress or omit.
- **Absence claims** ("no prior review has examined X") — cannot be
  verified from any single source. This is a search-completeness claim;
  route it to `novelty-check` instead of trying to verify it against one
  paper.

## Procedure

1. For each `@citekey` in the draft, extract the exact claim it's
   attached to.
2. Classify the claim type (above) to decide fetch depth.
3. Fetch the source at that depth and check three things independently:
   the finding exists, the direction/magnitude matches, and the
   population/context matches (a finding in preterm infants cited to
   support a term-infant claim is wrong even if the numbers match).
4. Flag mismatches with the specific discrepancy, not just "citation
   doesn't support claim" — state what the source actually says versus
   what the draft says, so the fix is a one-line edit, not a re-research
   task.
5. Do not silently soften the draft's claim to match the source, and do
   not silently drop the citation. Surface the mismatch for a decision.

## Anti-patterns

- Treating "the paper is real and on-topic" as sufficient — that only
  clears retrieval, not support.
- Re-using a prior verification pass's result for a claim that has since
  been reworded.
- Verifying the first citation in a string of three and assuming the
  other two are fine because they're adjacent.
