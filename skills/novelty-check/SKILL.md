---
name: novelty-check
description: Use before registering a systematic review protocol, and again before submitting the finished review, to search for duplicate or closely competing registrations and publications. Trigger phrases "check for duplicate registrations", "novelty check", "has this review been done before", "competitor search", "re-run before submission". Do NOT use for verifying an individual citation's content — use `verifying-citations`. Complements `systematic-review`'s registration stage.
---

# Novelty check

> **Glossary:** unfamiliar with **PROSPERO**, **PECO/PICO**?
> See [skills/_glossary.md](../_glossary.md).

## Why this is its own skill

Registering — or worse, publishing — a systematic review that duplicates
an active, unpublished registration wastes the other team's effort and
your own, and a reviewer or editor who finds the duplicate late in the
process will treat it as a serious oversight. This is a distinct search
task from the review's own literature search: you are not looking for
primary studies, you are looking for *other reviews with an overlapping
PECO*, whether registered, in progress, or published.

This check has a **shelf life**. A registry search from months ago is not
current — anyone can register a protocol at any time, and a "no
duplicates found" result is only true as of the date it was run.

## Procedure

1. **Search the relevant protocol registry** (PROSPERO for health-related
   reviews) using the review's own PECO terms, not just its working
   title — titles vary more than the underlying question does. Search
   multiple field combinations: title, review question, population.
2. **Classify every hit found**, not just the closest one:
   - *Direct duplicate* — same PECO, no publication located yet. This is
     the finding that should change your plan, not just get a footnote:
     contact the registering team, narrow your PECO to a genuinely
     distinct angle, or proceed with an explicit justification for the
     overlap.
   - *Adjacent/competing* — overlapping population or exposure but a
     different primary objective or outcome. Note it in the rationale
     section as the comparator your review distinguishes itself from, and
     be specific about *how* it differs — vague differentiation reads as
     evasive to a reviewer who found the same competing registration.
   - *Completed and published* — search whether the registration has a
     linked publication. A registration with no located publication after
     a long interval is informative (may indicate an abandoned or delayed
     project) but is not the same as "does not exist" — treat it as
     Direct duplicate for planning purposes until it's been resolved.
3. **Search the general literature** (not just the registry) for the same
   PECO, since not every review gets registered. A published review
   covering near-identical ground with no PROSPERO record is exactly as
   disqualifying as a registered one.
4. **Document the procedure, not just the result**: the exact queries
   run, the registries/databases searched, and the date. This makes the
   check re-runnable rather than a one-time claim to be trusted forever.
5. **Re-run before submission.** Time between registration and submission
   is exactly the window in which a competing team could register or
   publish. This is not paranoia — it's the same empirical-integrity
   principle applied to a claim of absence: "no duplicates" is a search
   result with a timestamp, not a permanent fact.

## Scripts

`${CLAUDE_PLUGIN_ROOT:-.}/scripts/prospero_search.py` queries PROSPERO
directly (its site is a JS app that plain fetches can't read). Search by
PECO terms across `ALL`/`TI`/`RQ`/`PA` fields, or pull one registration's
full record with the `AN` field code. See the script's own docstring for
usage and for what to do if PROSPERO's undocumented endpoint changes.

## What "distinct enough" looks like

A new review is defensibly distinct from a close competitor when at least
one of PECO's four elements differs materially, and the rationale section
says so explicitly and specifically — not "this review takes a broader
view" but "the competing registration is limited to shotgun metagenomics;
this review's primary objective is method-dependence across sequencing
platforms, for which shotgun-only studies are one comparator, not the
whole evidence base." A reviewer checking the registry should reach your
own conclusion about the distinction before finishing your rationale
paragraph.
