---
name: grounded-citations
description: Use when inserting a new citation into a protocol, manuscript, or search strategy — attributing a finding to a source, or summarizing what a paper says, for the first time. Trigger phrases "cite this", "add a citation for X", "what does Smith 2021 report", "summarize this paper's findings". Do NOT use for auditing a citation that is already in a draft — use `verifying-citations`. Do NOT use for Zotero library housekeeping — use `zotero-operations`. Specializes `empirical-integrity` for the citation case.
---

# Grounded citations

> **Glossary:** unfamiliar with **DOI**, **PMID**, **MeSH**, **E-utilities**?
> See [skills/_glossary.md](../_glossary.md).

## The rule

Never write a citation from memory of what a paper "probably says" — from
its title, from a search-result snippet, or from training-time familiarity
with the topic. Resolve the actual source, read the actual claim, then
write the sentence. Insertion order matters: fetch first, write second —
never the reverse with a "verify later" intention, because later rarely
happens and the sentence is now load-bearing.

## Why the search result is not the source

A database record (a PubMed esummary, a Zotero item, a Google Scholar
snippet) tells you a paper *exists* and roughly what it's about. It does
not tell you what the paper *found*. Three ways this bites:

- **Same first author, wrong paper.** A search can resolve to an erratum,
  a commentary, or a companion methods paper before the paper you mean —
  e.g. querying a well-known 2015 microbiome cohort study by author and
  year can surface the *erratum* record (a short correction notice) ahead
  of the original article, because both share the author, year, and
  journal. Fetch the actual abstract and confirm it contains the finding
  before citing — a correction notice has no results section.
- **Title implies a finding the abstract doesn't support.** Titles are
  written to be findable, not to be complete claims. "X is associated
  with Y" in a title can mean anything from a strong RCT result to a
  single secondary-outcome trend the authors themselves downplay in
  the discussion.
- **The number you want is in the full text, not the abstract.** Effect
  sizes, subgroup results, and exact p-values are frequently absent from
  the abstract. If the sentence needs a specific number, fetch full text
  or the specific table — do not approximate from the abstract's
  qualitative language.

## Procedure

1. Resolve the source: PMID/DOI lookup or Zotero item, not a search
   snippet.
2. Fetch the abstract at minimum (`efetch` with
   `rettype=abstract&retmode=text` for PubMed; a Zotero child note or
   attached PDF for library items). Fetch full text if the claim needs a
   specific number, a quoted phrase, or a subgroup/secondary result.
3. Confirm the fetched text actually contains the claim being attributed
   to it. If it doesn't, the citation is wrong even if the topic matches —
   find the correct source or drop the claim.
4. Write the sentence with the citation attached in the same step. Use the
   stable identifier (DOI or PMID) as the anchor, not a URL that could
   rot.
5. Rate-limit and be a well-behaved API citizen: sleep between calls to a
   free public API (e.g. ~0.35s between NCBI E-utilities calls) rather
   than firing a burst.

## Scripts

`${CLAUDE_PLUGIN_ROOT:-.}/scripts/pubmed_eutils.py` gives `search`,
`summary`, and `abstract` subcommands over NCBI E-utilities, rate-limited
by default. Use `abstract <pmid>` as the minimum fetch before writing any
PubMed-indexed citation.

## When this escalates

If a claim will appear as a direct quote, a specific effect estimate, or
a number a reviewer could plausibly fact-check by opening the paper —
treat that as mandatory full-text retrieval, not abstract-level
paraphrase. Downstream, `verifying-citations` re-checks this same bar
against the *finished* draft, so getting it right here saves a revision
cycle.
