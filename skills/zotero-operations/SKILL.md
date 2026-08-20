---
name: zotero-operations
description: Use for structuring and maintaining a Zotero library across a systematic review's lifecycle — collections per stage, deduplication, PDF attachment, inclusion/exclusion tagging, and export for screening or writing. Trigger phrases "set up the Zotero library", "dedupe Zotero", "tag these as excluded", "export the library for screening", "attach the PDFs". For the underlying API/CLI/MCP mechanics (authentication, pagination, write endpoints), use the imported `pyzotero` skill — this skill is the review-workflow layer on top of it.
---

# Zotero operations

> **Glossary:** unfamiliar with **BBT**, **MCP**, **CSL**, **DOI**?
> See [skills/_glossary.md](../_glossary.md).

## Library structure for a review

Set this up once, at protocol stage, not improvised mid-screening:

- **One collection per PRISMA stage**: `01-search-results` (raw,
  deduplicated import from all databases), `02-title-abstract-screen`,
  `03-full-text-screen`, `04-included`, `05-excluded` (with a tag for
  exclusion reason on each item, not a separate untracked list).
- **Saved searches, not manual sorting**, for anything derivable from
  item metadata or tags — e.g. "included AND missing-PDF" as a saved
  search surfaces retrieval gaps automatically instead of requiring a
  periodic manual audit.
- **A stable citation key per item from day one** (Better BibTeX if
  available). Keys assigned late, after a manuscript already references
  items informally, force a error-prone rename pass across every citing
  document.

## Deduplication

- Match on DOI first — it's the only identifier reliable across database
  exports. Fall back to normalized title + first-author surname + year
  for records without a DOI (preprints, older records, conference
  abstracts), and treat fuzzy matches as candidates for manual
  confirmation, not automatic merges — false-positive merges silently
  drop a record from the corpus.
- Deduplicate *before* reporting a "records after deduplication" count in
  the search-strategy document (see `empirical-integrity`) — dedupe the
  library, then count it, not the reverse.
- Record the dedup method used. "Deduplicated in Zotero" without saying
  DOI-match vs. fuzzy-match is not reproducible.

## PDF attachment and full text

- Attach PDFs at full-text screening stage, not opportunistically during
  title/abstract screening — an item with a PDF looks more "settled" than
  one without, which biases screeners toward treating it as already
  included.
- When a PDF can't be retrieved automatically (paywalled, no institutional
  access), tag the item rather than leaving it silently missing — a
  missing-PDF item that's about to be marked included needs a manual
  retrieval attempt before extraction, or an explicit note that it's
  being excluded for inaccessibility (which is itself a PRISMA-reportable
  exclusion reason, distinct from "not relevant").

## Tagging discipline

- Exclusion tags should match the PRISMA exclusion-reason categories the
  protocol committed to, applied consistently — a screener inventing a
  new ad hoc reason mid-screening is a signal the eligibility criteria
  need clarifying, not a signal to add another tag.
- Keep review-workflow tags (stage, exclusion reason, screener initials)
  separate from content tags (topic, population) — mixing them makes both
  kinds of saved search unreliable.

## Scripts

`${CLAUDE_PLUGIN_ROOT:-.}/scripts/zotero_library_audit.py` checks a
library for duplicate DOIs, included items missing a PDF, and excluded
items missing an exclusion-reason tag (`duplicates`, `missing-pdfs
--collection <name>`, `missing-exclusion-tags --collection <name>`).
Treat its output as a worklist, not an auto-fix — see the script's own
docstring. For lower-level API/CLI/MCP operations, use the imported
`pyzotero` skill.

## Export

- Export for screening tools or manuscript reference lists via the
  library's canonical citation keys, not by re-typing references — a
  hand-typed reference list is exactly where a verified citation quietly
  becomes an unverified one (see `empirical-integrity`).
- When exporting a bibliography in a specific style (e.g. Vancouver for a
  biomedical journal), confirm the CSL style matches the target journal's
  actual current style, not a remembered approximation of it — styles
  are updated by their maintainers and a cached local copy can drift.
