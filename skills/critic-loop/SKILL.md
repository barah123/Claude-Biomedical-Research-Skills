---
name: critic-loop
description: Use when a manuscript, protocol, or review draft needs a thorough pre-submission critique — running several independent critic passes in parallel and reconciling their findings, rather than one pass trying to catch everything at once. Trigger phrases "review this draft before submission", "critique the manuscript", "run the critics", "get this ready for review". Do NOT use to apply the resulting fixes — hand the reconciled findings to `manuscript-revision` for that.
---

# Critic loop

> **Glossary:** unfamiliar with **RoB 2**, **ROBINS-I**, **GRADE**,
> **PRISMA**? See [skills/_glossary.md](../_glossary.md).

## Why parallel, independent critics

A single critique pass reading for everything at once tends to catch
whatever category of problem it happens to focus on first and under-weight
the rest — a critic hunting for statistical errors reads past a citation
that doesn't support its claim, because that's not what it's looking for.
Splitting the critique into a small number of *independent* passes, each
with a narrow brief, catches more because each pass isn't competing with
the others for attention within one read-through.

**Independent** is the operative word: each critic should form its
judgment without seeing the others' output first. Run them in parallel
and reconcile afterward, not sequentially with each critic primed by the
last one's comments — sequential critique converges on whatever the first
critic noticed and stops looking past it.

## The critic set for a biomedical review or manuscript

Adapt this list to what the document actually is (protocol vs. finished
manuscript), but as a default:

1. **Evidence critic** — loads `verifying-citations`. For every claim with
   a citation, does the source actually support it at the stated
   strength? For every claim *without* one that should have one, flag the
   gap.
2. **Methodology critic** — loads `systematic-review`. Does the search
   strategy match what's described in methods? Is the risk-of-bias
   instrument appropriate to the study designs included (RoB 2 vs.
   ROBINS-I, not one applied to both)? Does the PRISMA flow diagram's
   numbers reconcile with the text?
3. **Statistics critic** — for any quantitative synthesis: are effect
   estimates, confidence intervals, and heterogeneity statistics
   internally consistent, and does the certainty rating (if GRADE is
   used) actually reflect the stated limitations rather than being copied
   across outcomes?
4. **Novelty/scope critic** — loads `novelty-check`. Does the rationale's
   differentiation from competing reviews still hold, or has a newer
   registration/publication since narrowed the gap the review claims to
   fill?
5. **Consistency critic** — do the protocol, search-strategy document, and
   any registered record (PROSPERO) still agree with each other and with
   the manuscript? A scope change made in one document during revision is
   the most common way these drift apart.

## Procedure

1. Confirm the draft is actually ready for critique — a draft with known
   placeholder sections wastes a critic pass on comments that will be
   invalidated once the section is written.
2. Dispatch the critics in parallel, each with only the draft (and its
   supporting documents) as input — not each other's findings.
3. Collect findings and de-duplicate: the same underlying problem often
   surfaces from two critics (e.g. evidence critic flags a citation
   mismatch that the consistency critic also flags as a scope drift) —
   merge these into one item rather than reporting it twice.
4. Rank by severity: a citation that doesn't support its claim or a
   risk-of-bias tool applied to the wrong study design outranks a
   phrasing suggestion.
5. Hand the ranked, de-duplicated list to `manuscript-revision`.

## Anti-patterns

- Running critics sequentially and calling it "parallel" because they
  happen in the same session — sequential critique lets earlier findings
  anchor later ones.
- One critic silently expanding scope into another's brief (the
  statistics critic starting to re-litigate eligibility criteria) — that
  dilutes both the depth of its actual brief and the clarity of the
  finding's origin.
- Treating critic output as a checklist to clear rather than a set of
  judgment calls — some findings are correct but the right response is a
  documented decision not to change anything (see `manuscript-revision`).
