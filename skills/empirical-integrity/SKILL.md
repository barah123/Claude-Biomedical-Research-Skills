---
name: empirical-integrity
description: Use before writing any number, date, hit count, citation, or factual claim into a protocol, manuscript, or search-strategy document. Trigger phrases "how many results", "what year did X happen", "cite the finding that", "update the hit count", "write the abstract summary". Do NOT use for inserting a citation for a specific claim (that is a two-step process handled by `grounded-citations`) or for auditing citations already in a draft (`verifying-citations`). This is the umbrella rule both of those specialize.
---

# Empirical integrity

> **Glossary:** unfamiliar with **MeSH**, **DOI**, **PMID**, **E-utilities**,
> **MCP**? See [skills/_glossary.md](../_glossary.md).

## The rule

Never write a number, date, or factual claim into a deliverable from memory
or from a model's training-time knowledge. If it can be checked against a
live, authoritative source, check it — every time, not just the first time.

This is stricter than ordinary citation hygiene. It covers:

- **Search hit counts.** "1,847 records" is an *executed result*, not an
  estimate. If a database, query, or date range changes, re-run the search
  and replace the number — never hand-edit a count to match a narrative.
- **Dates and version facts.** When a MeSH heading entered the vocabulary,
  when a tool was released, when a trial completed — verify against the
  source of record (MeSH browser, ClinicalTrials.gov, the journal's own
  metadata), not recollection.
- **Findings attributed to a paper.** Covered in detail by
  `grounded-citations` (insertion) and `verifying-citations` (audit).

## Why this is stricter than it sounds

Two failure modes look identical in the final document but come from
opposite errors:

1. **Confident but wrong.** A model's training data contains the *wrong*
   version of a fact — a superseded count, a retracted figure, a paper
   that was later corrected. Nothing in the output signals this; it reads
   exactly as fluent as the correct version.
2. **Right at the time, stale now.** A number was correct when first
   pulled but the underlying source has since changed (a database was
   re-indexed, a trial's status updated, a preprint was published).

Both are invisible to a reader. The only defense is re-verification at
write time, not confidence calibration.

## Procedure

1. Before writing a number/date/claim, identify the authoritative live
   source for it (a database query, an API call, a primary document).
2. Execute the check. Do not rely on a cached memory of having checked it
   earlier in the session if the document is being finalized later — state
   goes stale.
3. Write the value *and*, in the surrounding documentation (methods
   section, changelog, commit message), the fact that it was executed on a
   given date. A number without a "when checked" is not reproducible.
4. If a number in an existing document is being reused rather than
   re-derived, treat that as a finding for `fact-check` / `verifying-citations`
   before trusting it — do not propagate an unverified number forward.

## Anti-patterns

- Editing a hit count to make a narrative claim ("nearly 2,000 records")
  match, instead of the other way around.
- Writing "approximately" in front of a number that a query would give
  exactly.
- Treating a number verified three conversations ago as still current
  without re-checking, when the underlying query, database, or date range
  could plausibly have changed.
- Citing a fact from general knowledge because it "seems well known" —
  well-known facts are exactly the ones worth a ten-second check, because
  being wrong about one is maximally embarrassing.
