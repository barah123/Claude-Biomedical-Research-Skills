#!/usr/bin/env python3
"""Query PubMed/MEDLINE via NCBI E-utilities, for the `grounded-citations`,
`verifying-citations`, and `systematic-review` skills.

    # Count hits and list PMIDs for a query
    python3 pubmed_eutils.py search '(breastfeeding[tiab] OR breast feeding[mesh]) AND infant gut microbiome[tiab]'

    # Titles + journal + year for a list of PMIDs (for a search-strategy doc)
    python3 pubmed_eutils.py summary 25974306 26308884

    # Full abstract text for one PMID (for grounded-citations / verifying-citations)
    python3 pubmed_eutils.py abstract 25974306

Always resolve a citation with `abstract` (or full text, fetched
separately, for a claim that needs an exact number or quote) before
writing it into a document — see the `grounded-citations` skill. A
title or summary result is not sufficient evidence of what a paper found.

Respects NCBI's public rate limit (~3 requests/sec without an API key) by
sleeping between calls. Set NCBI_API_KEY in the environment to raise the
limit to 10/sec and stop the sleep from being conservative about it.
"""

import os
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
SLEEP = 0.35  # seconds between calls; keeps well under the 3/sec public cap


def _get(path, params):
    api_key = os.environ.get("NCBI_API_KEY")
    if api_key:
        params = {**params, "api_key": api_key}
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read().decode()
    time.sleep(SLEEP)
    return data


def esearch(term, retmax=100, extra=None):
    """Return (total_count, [pmids]) for a PubMed query term."""
    params = {"db": "pubmed", "term": term, "retmax": retmax, "retmode": "json"}
    if extra:
        params.update(extra)
    import json
    result = json.loads(_get("esearch.fcgi", params))["esearchresult"]
    return int(result["count"]), result.get("idlist", [])


def esummary(pmids):
    """Return {pmid: {title, journal, year, ...}} for a list of PMIDs."""
    import json
    params = {"db": "pubmed", "id": ",".join(pmids), "retmode": "json"}
    result = json.loads(_get("esummary.fcgi", params))["result"]
    return {pmid: result[pmid] for pmid in result.get("uids", [])}


def efetch_abstract(pmid):
    """Return the plain-text abstract for one PMID."""
    params = {"db": "pubmed", "id": pmid, "rettype": "abstract", "retmode": "text"}
    return _get("efetch.fcgi", params)


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)

    command = sys.argv[1]

    if command == "search":
        if len(sys.argv) < 3:
            raise SystemExit("usage: pubmed_eutils.py search '<query>'")
        term = sys.argv[2]
        total, pmids = esearch(term)
        print(f'"{term}" -> {total} result(s)')
        for pmid in pmids:
            print(pmid)

    elif command == "summary":
        pmids = sys.argv[2:]
        if not pmids:
            raise SystemExit("usage: pubmed_eutils.py summary <pmid> [pmid ...]")
        records = esummary(pmids)
        for pmid in pmids:
            record = records.get(pmid)
            if not record:
                print(f"{pmid}\t(not found)")
                continue
            journal = record.get("fulljournalname", record.get("source", "?"))
            year = (record.get("pubdate") or "?").split(" ")[0]
            print(f"{pmid}\t{year}\t{journal}\t{record.get('title', '?')}")

    elif command == "abstract":
        if len(sys.argv) != 3:
            raise SystemExit("usage: pubmed_eutils.py abstract <pmid>")
        print(efetch_abstract(sys.argv[2]))

    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
