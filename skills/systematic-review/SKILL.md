---
name: systematic-review
description: Use when running a health-science systematic review or scoping review — PRISMA-P protocol drafting, PROSPERO registration, multi-database search strategy, PRISMA 2020 screening and flow diagram, risk-of-bias assessment, and narrative or GRADE synthesis. Trigger phrases "systematic review", "SLR", "PRISMA", "PROSPERO", "screen papers", "search strategy", "risk of bias". Do NOT use for isolated Zotero enrichment — use `zotero-operations`; for the duplicate-registration check — use `novelty-check`; for citation-level fact-checking — use `verifying-citations`. Covers biomedical/health-science reviews specifically (RoB 2, ROBINS-I, GRADE, PROSPERO); for social-science evidence synthesis without a health outcome, these instruments don't apply and a lighter protocol may fit better.
---

# Systematic review

> **Glossary:** unfamiliar with **PRISMA**, **PRISMA-P**, **PROSPERO**,
> **RoB 2**, **ROBINS-I**, **GRADE**, **MOOSE**, **PECO/PICO**, **MeSH**,
> **reviewer-hours**? See [skills/_glossary.md](../_glossary.md).

## Where this fits

A health-science systematic review has a strict document lifecycle:
protocol → registration → search → screening → extraction → risk of bias
→ synthesis → reporting. This skill governs the methodological shape of
each stage. `grounded-citations`/`verifying-citations` govern how any
individual claim gets sourced along the way; `novelty-check` governs the
one-time gate before registration; `zotero-operations` governs the
reference-library mechanics that back screening and extraction.

## Protocol stage (PRISMA-P)

Before any search is executed for real (test queries to scope feasibility
are fine), the protocol should fix:

- **PECO/PICO** — population, exposure or intervention, comparator,
  outcome(s) — stated precisely enough that a second person could apply
  the eligibility criteria without asking you a clarifying question.
- **Inclusion/exclusion criteria**, each with a one-line rationale.
  Criteria without a stated rationale tend to get silently relaxed under
  screening-fatigue pressure; the rationale is what stops that.
- **Date range and its rationale**, checked empirically, not assumed. If a
  floor date is being considered to cut volume, quantify what fraction of
  records it actually drops before adopting it — a plausible-sounding
  cutoff can discard a small fraction of records while removing an entire
  methodological era (e.g. pre-amplicon-sequencing-variant studies) that
  the review's own objectives depend on.
- **Primary vs. secondary outcomes**, and for any outcome that isn't a
  hard eligibility gate, say so explicitly — otherwise a screener will
  quietly start excluding records that don't report it.
- **Synthesis plan** — narrative, GRADE-rated narrative, or meta-analysis
  — decided before results are seen, not chosen post hoc based on how
  heterogeneous the retrieved studies turn out to be.

Register the protocol on PROSPERO (or the applicable registry) before
screening begins. Run `novelty-check` first — registering a near-duplicate
of an active registration is the single most avoidable failure mode at
this stage.

## Search strategy

- **Pair every MeSH/controlled-vocabulary heading with a free-text
  `[tiab]` term for the same concept.** Indexing is not retrospective: a
  heading that entered the vocabulary in a given year does not tag
  earlier records, so a MeSH-only search silently loses the whole
  pre-indexing era for that concept. In practice this can be roughly half
  of the earliest years of a corpus and close to half of the most recent
  (not-yet-indexed) years — MeSH-only is not a minor gap, it's structural.
- **Join comparator/exposure arms with OR, not AND**, when a cohort can
  legitimately belong to more than one arm in the same sentence — e.g. a
  cohort paper describing "breastfed and formula-fed infants" in one
  description should not be require both terms to co-occur if the
  eligibility criterion is "the study reports *either* arm." An AND here
  silently drops studies that describe both groups together rather than
  contrasting them in separate sentences. Decide this explicitly and
  document it in the search-strategy doc — don't leave it implicit in the
  query string where a future edit can flip it back by accident.
- **Document per-database strategies separately**, including field codes,
  because syntax does not transfer between databases (MeSH ≠ Emtree;
  PubMed's `[tiab]` ≠ CINAHL's field codes). Flag any database whose
  controlled vocabulary you could not verify (subscription-only
  thesauri) rather than guessing at the mapping.
- **Validate with a known-item test**: before trusting the full search,
  confirm it retrieves a small set of papers you already know should be
  in scope. A search that misses a known landmark paper has a strategy
  bug, not a corpus that happens to be smaller than expected.
- **Watch for review-filtered searches missing pooled reanalyses.** A
  search restricted to the "systematic review" or "meta-analysis"
  publication-type filter will miss a highly-cited pooled reanalysis that
  MEDLINE indexes as original research. If a comparator study like that
  is central to the rationale, give it its own unfiltered search arm.
- Record **executed hit counts with the date run** — see
  `empirical-integrity`. A hit count in the search-strategy document that
  can't be reproduced by re-running the documented query is a defect.

## Screening (PRISMA 2020)

- Estimate reviewer-hours before committing to a strategy: records ×
  minutes-per-record × number of screeners. This number should reach the
  team before screening starts, not after — it's the input to whether you
  need a second screener, a narrower eligibility gate, or a different
  timeline.
- Track exclusions at full-text stage with a reason, using PRISMA's
  standard exclusion-reason categories where possible, so the flow
  diagram can be generated from the data rather than reconstructed from
  memory afterward.
- Deduplicate before counting records screened, and report the
  deduplication method (DOI match, then title/author/year fuzzy match) —
  "3,500 unique records" is meaningless without knowing how duplicates
  were identified.

## Risk of bias and synthesis

- **RoB 2** for randomized trials, **ROBINS-I** for non-randomized/
  observational studies — do not apply RoB 2 to an observational cohort;
  its domains (randomization process, deviations from intended
  intervention) don't map.
- If synthesis is narrative rather than meta-analytic, still rate
  certainty per outcome with **GRADE** where feasible — "narrative" is not
  a reason to skip a structured certainty judgment, it's a reason the
  judgment can't be a pooled effect estimate.
- For reviews pooling observational studies quantitatively, report
  against **MOOSE** in addition to PRISMA.

## Scripts

`${CLAUDE_PLUGIN_ROOT:-.}/scripts/pubmed_eutils.py` wraps NCBI E-utilities
for search hit-counting, summaries, and abstract retrieval, with built-in
rate limiting. `${CLAUDE_PLUGIN_ROOT:-.}/scripts/prospero_search.py`
queries PROSPERO directly for registration and novelty checks.

## Keeping documents consistent

A change to scope, eligibility criteria, or objectives during drafting
typically has to propagate to: the protocol document, the search-strategy
document, the registered PROSPERO record (via an amendment, not a silent
edit), and any already-drafted rationale text that references the old
scope. Treat a scoping decision as settled once it's recorded with its
rationale — reopening it means deliberately revising all of the above, not
editing one document in isolation.
