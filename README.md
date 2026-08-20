# Claude Biomedical Research Skills

A [Claude Code](https://claude.com/claude-code) plugin: a skills protocol
for biomedical systematic review — MCP-grounded citations, empirical
integrity, PRISMA/PROSPERO systematic reviews, novelty checks, Zotero
operations, and parallel-critic manuscript revision — plus a curated set
of bioinformatics, clinical, and scientific-communication skills for
health-science research.

It ships two layers:

- **8 original protocol skills** (`skills/grounded-citations`,
  `verifying-citations`, `empirical-integrity`, `systematic-review`,
  `novelty-check`, `zotero-operations`, `critic-loop`,
  `manuscript-revision`) that encode the *procedure* — how to search,
  cite, screen, register, and revise a health-science review so that
  every claim in the final document is traceable to a live source.
- **54 imported domain skills**, curated from
  [K-Dense's scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)
  (MIT, see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)), covering
  bioinformatics, clinical research, cheminformatics, and scientific
  writing/communication tooling.

## Why this exists

The protocol layer was distilled from running an actual PROSPERO-bound
systematic review (breastfeeding vs. formula feeding and the infant gut
microbiome) end to end — the mistakes that cost real time there are
exactly what these skills guard against: a citation search resolving to
a paper's erratum instead of the paper itself, a MeSH-only search
silently losing half a decade of free-text-only records, a comparator
query joined with `AND` instead of `OR` and dropping cohorts that
describe both study arms in one sentence, a hit count that goes stale
the moment the underlying query changes. See `empirical-integrity` and
`grounded-citations` for the general rules these specific failures
generalize into.

## Installation

From within Claude Code:

```
/plugin marketplace add barah123/claude-biomedical-research-skills
/plugin install biomedical-research
```

Skills load automatically once the plugin is enabled — Claude Code
matches your request against each skill's `description` and pulls in the
relevant `SKILL.md` (and its `references/`, if any) on demand.

## Protocol skills

| Skill | Use it for |
|---|---|
| [`empirical-integrity`](skills/empirical-integrity/SKILL.md) | The umbrella rule: never write a number, date, or claim from memory — verify against a live source, every time. |
| [`grounded-citations`](skills/grounded-citations/SKILL.md) | Inserting a *new* citation while drafting — fetch and confirm the source before writing the sentence. |
| [`verifying-citations`](skills/verifying-citations/SKILL.md) | Auditing citations already in a draft — does the source still support the claim attached to it. |
| [`systematic-review`](skills/systematic-review/SKILL.md) | PRISMA-P protocol drafting, PROSPERO registration, multi-database search strategy, PRISMA 2020 screening, RoB 2/ROBINS-I, GRADE synthesis. |
| [`novelty-check`](skills/novelty-check/SKILL.md) | Searching for duplicate/competing registrations before registering and again before submitting. |
| [`zotero-operations`](skills/zotero-operations/SKILL.md) | Structuring a Zotero library across the review lifecycle — collections, dedup, PDF attachment, exclusion tagging. |
| [`critic-loop`](skills/critic-loop/SKILL.md) | Running independent, parallel critique passes (evidence, methodology, statistics, novelty, consistency) before submission. |
| [`manuscript-revision`](skills/manuscript-revision/SKILL.md) | Applying critique findings — reconciling conflicts, tracking fixed/rejected/deferred, keeping a revision record. |

Three helper scripts back these skills (`scripts/`): `pubmed_eutils.py`
(rate-limited PubMed search/summary/abstract retrieval), `prospero_search.py`
(queries PROSPERO's undocumented internal API, since its site is a JS app
plain fetches can't read), and `zotero_library_audit.py` (duplicate-DOI,
missing-PDF, and missing-exclusion-tag checks via `pyzotero`).

## Imported domain skills

Curated from 163 available in the source repository down to the subset
relevant to biomedical and general research work. Full attribution and
license text in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

<details>
<summary><strong>Bioinformatics, genomics &amp; omics</strong> (14)</summary>

biopython, bioservices, pysam, scanpy, anndata, scvi-tools, pydeseq2,
bulk-rnaseq, gget, genomic-coordinates, genomic-intelligence,
pathway-enrichment, phylogenetics, database-lookup
</details>

<details>
<summary><strong>Clinical &amp; health</strong> (6)</summary>

pkpd-modeling, clinical-decision-support, clinical-reports,
treatment-plans, pyhealth, pathogen-variant-surveillance
</details>

<details>
<summary><strong>Medical imaging &amp; pathology</strong> (3)</summary>

pydicom, histolab, pathml
</details>

<details>
<summary><strong>Cheminformatics &amp; drug discovery</strong> (4)</summary>

rdkit, datamol, medchem, molfeat
</details>

<details>
<summary><strong>Knowledge graphs &amp; databases</strong> (3)</summary>

primekg, ncats-arax, depmap
</details>

<details>
<summary><strong>Regulatory &amp; quality</strong> (2)</summary>

iso-standards-readiness, analytical-method-validation
</details>

<details>
<summary><strong>Literature &amp; citation tools</strong> (7)</summary>

literature-review, citation-management, pyzotero, paper-lookup,
paperclip, scholar-evaluation, peer-review
</details>

<details>
<summary><strong>Research methodology</strong> (6)</summary>

hypothesis-generation, experimental-design, statistical-analysis,
statistical-power, scientific-critical-thinking, ontology-term-resolution
</details>

<details>
<summary><strong>Scientific writing &amp; communication</strong> (7)</summary>

scientific-writing, pdf, docx, xlsx, pptx, scientific-schematics,
markdown-mermaid-writing
</details>

<details>
<summary><strong>Data analysis</strong> (2)</summary>

exploratory-data-analysis, uncertainty-and-units
</details>

## Requirements

The domain skills document their own per-package requirements (Python
versions, API keys) in each `SKILL.md`'s frontmatter. For the bundled
scripts:

- `scripts/pubmed_eutils.py` and `scripts/prospero_search.py` — Python 3
  standard library only. Set `NCBI_API_KEY` to raise the PubMed rate
  limit from 3 to 10 requests/second.
- `scripts/zotero_library_audit.py` — requires `pyzotero`
  (`pip install pyzotero`) and `ZOTERO_API_KEY` / `ZOTERO_LIBRARY_ID` /
  `ZOTERO_LIBRARY_TYPE` in the environment.

## License

MIT for this repository's own content — see [LICENSE](LICENSE). Imported
skills retain their original MIT license and copyright; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Acknowledgments

- [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)
  — source of the 54 imported domain skills.
- [mronkko/claude-academic-research](https://github.com/mronkko/claude-academic-research)
  — structural and conceptual inspiration for the protocol-skill layer
  (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for exactly what
  was and wasn't reused).
