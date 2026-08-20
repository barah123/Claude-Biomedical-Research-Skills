# Third-party notices

This plugin bundles 54 of the 61 skills in `skills/` unmodified from
[K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)
(mirrored at [barah123/scientific-agent-skills](https://github.com/barah123/scientific-agent-skills)),
curated down to the subset relevant to biomedical and general research
workflows. They are included under the original MIT license, reproduced
below, with copyright retained by K-Dense Inc.

The remaining 8 skills — `critic-loop`, `empirical-integrity`,
`grounded-citations`, `manuscript-revision`, `novelty-check`,
`systematic-review`, `verifying-citations`, and `zotero-operations` — are
original to this repository, written for the biomedical-review workflow
(PRISMA/PRISMA-P, PROSPERO, RoB 2/ROBINS-I, GRADE) and copyright Philip
Appiah under this repository's own MIT license (see `LICENSE`).

## Imported skills (K-Dense Inc., MIT)

analytical-method-validation, anndata, biopython, bioservices,
bulk-rnaseq, citation-management, clinical-decision-support,
clinical-reports, database-lookup, datamol, depmap, docx,
experimental-design, exploratory-data-analysis, genomic-coordinates,
genomic-intelligence, gget, histolab, hypothesis-generation,
iso-standards-readiness, literature-review, markdown-mermaid-writing,
medchem, molfeat, ncats-arax, ontology-term-resolution, paper-lookup,
paperclip, pathml, pathogen-variant-surveillance, pathway-enrichment,
pdf, peer-review, phylogenetics, pkpd-modeling, pptx, primekg, pydeseq2,
pydicom, pyhealth, pysam, pyzotero, rdkit, scanpy, scholar-evaluation,
scientific-critical-thinking, scientific-schematics, scientific-writing,
scvi-tools, statistical-analysis, statistical-power, treatment-plans,
uncertainty-and-units, xlsx

## Structural acknowledgment

The `.claude-plugin/plugin.json` + `.claude-plugin/marketplace.json` +
`skills/*/SKILL.md` layout, and the naming/scoping conventions for the
protocol-layer skills above (grounded vs. audit-time citation checks, a
parallel critic loop feeding a revision skill, dedicated Zotero-operations
and empirical-integrity skills), were inspired by
[mronkko/claude-academic-research](https://github.com/mronkko/claude-academic-research)
(MIT, © Mikko Rönkkö), a plugin built for the same purpose in a
social-science research context. No code or SKILL.md text from that
repository is copied here — the skills in this section were written from
scratch for the biomedical/health-science case (PRISMA-P, PROSPERO, RoB 2,
ROBINS-I, GRADE), which that repository's own `systematic-review` skill
explicitly scopes out.

---

## MIT License (K-Dense Inc.)

```
MIT License

Copyright (c) 2025 K-Dense Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
