#!/usr/bin/env python3
"""Audit a Zotero library for the review-workflow gaps `zotero-operations`
cares about: duplicate DOIs, included items missing a PDF attachment, and
excluded items missing an exclusion-reason tag.

Requires `pyzotero` (see the imported `pyzotero` skill for the full API)
and three environment variables:

    ZOTERO_API_KEY
    ZOTERO_LIBRARY_ID
    ZOTERO_LIBRARY_TYPE   ("user" or "group", default "user")

Usage:

    python3 zotero_library_audit.py duplicates
    python3 zotero_library_audit.py missing-pdfs --collection 04-included
    python3 zotero_library_audit.py missing-exclusion-tags --collection 05-excluded

This is a starting point, not a replacement for reading the item list —
treat every flagged item as something to look at, not something to
auto-fix. A "duplicate" DOI can legitimately be a correction/erratum pair;
merging it automatically would be exactly the kind of silent data loss
`empirical-integrity` warns against.
"""

import argparse
import collections
import os
import sys

try:
    from pyzotero import zotero
except ImportError:
    raise SystemExit("pyzotero is required: pip install pyzotero")


def get_client():
    api_key = os.environ.get("ZOTERO_API_KEY")
    library_id = os.environ.get("ZOTERO_LIBRARY_ID")
    library_type = os.environ.get("ZOTERO_LIBRARY_TYPE", "user")
    if not api_key or not library_id:
        raise SystemExit(
            "Set ZOTERO_API_KEY and ZOTERO_LIBRARY_ID (and optionally "
            "ZOTERO_LIBRARY_TYPE) in the environment."
        )
    return zotero.Zotero(library_id, library_type, api_key)


def iter_items(client, collection_key=None):
    if collection_key:
        return client.everything(client.collection_items(collection_key))
    return client.everything(client.items())


def resolve_collection(client, name_or_key):
    if not name_or_key:
        return None
    for collection in client.everything(client.collections()):
        if name_or_key in (collection["key"], collection["data"]["name"]):
            return collection["key"]
    raise SystemExit(f"No collection found matching '{name_or_key}'")


def cmd_duplicates(client, args):
    by_doi = collections.defaultdict(list)
    for item in iter_items(client):
        doi = (item["data"].get("DOI") or "").strip().lower()
        if doi:
            by_doi[doi].append(item)

    found = False
    for doi, items in by_doi.items():
        if len(items) > 1:
            found = True
            print(f"DOI {doi} — {len(items)} items:")
            for item in items:
                print(f"  {item['key']}  {item['data'].get('title', '(no title)')}")
    if not found:
        print("No duplicate DOIs found.")


def cmd_missing_pdfs(client, args):
    collection_key = resolve_collection(client, args.collection)
    missing = []
    for item in iter_items(client, collection_key):
        if item["data"]["itemType"] in ("attachment", "note"):
            continue
        children = client.children(item["key"])
        has_pdf = any(
            c["data"].get("contentType") == "application/pdf" for c in children
        )
        if not has_pdf:
            missing.append(item)

    if not missing:
        print("No items missing a PDF.")
        return
    for item in missing:
        print(f"{item['key']}  {item['data'].get('title', '(no title)')}")


def cmd_missing_exclusion_tags(client, args):
    collection_key = resolve_collection(client, args.collection)
    missing = []
    for item in iter_items(client, collection_key):
        if item["data"]["itemType"] in ("attachment", "note"):
            continue
        tags = [t["tag"] for t in item["data"].get("tags", [])]
        if not any(t.startswith("exclude:") for t in tags):
            missing.append(item)

    if not missing:
        print("All items have an exclusion-reason tag (prefix 'exclude:').")
        return
    for item in missing:
        print(f"{item['key']}  {item['data'].get('title', '(no title)')}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("duplicates")

    p = sub.add_parser("missing-pdfs")
    p.add_argument("--collection", help="collection name or key")

    p = sub.add_parser("missing-exclusion-tags")
    p.add_argument("--collection", help="collection name or key")

    args = parser.parse_args()
    client = get_client()

    {
        "duplicates": cmd_duplicates,
        "missing-pdfs": cmd_missing_pdfs,
        "missing-exclusion-tags": cmd_missing_exclusion_tags,
    }[args.command](client, args)


if __name__ == "__main__":
    main()
