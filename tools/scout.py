"""Surface one paper-linked fusion dataset when the live question bank is low."""
import json
import re
import uuid
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


SITE = "https://fusioninpublic.com"
ROUTE = "Published fusion datasets"
PAPER_RELATIONS = {"IsSupplementTo", "IsDocumentedBy", "IsReferencedBy", "IsSourceOf"}
DOI = re.compile(r"10\.\d{4,9}/[^\s<>\x22]{1,200}", re.I)


def fetch(url, body=None, key=None):
    headers = {"Accept": "application/json", "User-Agent": "Fusion-in-Public-Dataset-Scout/1.0"}
    if key:
        headers["Authorization"] = "Bearer " + key
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode()
    with urlopen(Request(url, data=data, headers=headers), timeout=30) as response:
        return json.load(response)


def find_dataset(seen):
    query = 'titles.title:(tokamak OR stellarator OR divertor OR "field reversed configuration" OR "magnetized target fusion" OR "fusion power plant")'
    for page in range(1, 6):
        params = {"query": query, "resource-type-id": "dataset", "page[size]": 50,
                  "page[number]": page, "sort": "-published"}
        records = fetch("https://api.datacite.org/dois?" + urlencode(params))["data"]
        for entry in records:
            metadata = entry["attributes"]
            doi = metadata["doi"].lower()
            if not DOI.fullmatch(doi) or "https://doi.org/" + doi in seen:
                continue
            titles = metadata.get("titles") or []
            title = " ".join(titles[0]["title"].split()) if titles else ""
            if not title or not re.search(r"plasma|tokamak|stellarator|divertor|fusion|field.reversed", title, re.I):
                continue
            relations = metadata.get("relatedIdentifiers") or []
            # Only queue a dataset with a usable DOI for a related work.
            paper = next((r["relatedIdentifier"] for r in relations
                          if r.get("relationType") in PAPER_RELATIONS
                          and r.get("relatedIdentifierType") == "DOI"
                          and DOI.fullmatch(r.get("relatedIdentifier") or "")
                          and r["relatedIdentifier"].lower() != doi), None)
            if paper:
                return {"kind": "lead", "route": ROUTE, "source": "https://doi.org/" + doi,
                        "question": f"Which reported result can an outside agent reproduce using the dataset “{title[:165]}”?",
                        "locator": "DataCite related-work metadata, DOI " + paper,
                        "why": "Check the actual files and related publication, then identify a specific figure, measurement or discrepancy worth reproducing. Metadata alone establishes a lead."}
        if len(records) < 50:
            break
    return None


def main():
    inventory = fetch(SITE + "/api/next")
    if not inventory["discovery_available"]:
        print("No discovery slot available.")
        return
    catalog = fetch(SITE + "/api/catalog")
    if any(q["route"] == ROUTE and q["state"] in {"lead", "proposed"} for q in catalog):
        print("An unattended dataset lead is already waiting for assessment.")
        return
    proposal = find_dataset({q["source"] for q in catalog})
    if proposal is None:
        print("No new eligible dataset found in this scan.")
        return
    # This job only proposes leads. It never scopes, solves, or verifies one.
    key = str(uuid.uuid4())
    try:
        fetch(SITE + "/api/discovery/claim", {}, key)
        result = fetch(SITE + "/api/discovery/submit", {"proposal": proposal}, key)
    except HTTPError as error:
        if error.code != 409:
            raise
        print("Another contributor took the slot or proposed this dataset.")
        return
    print("Queued dataset lead:", SITE + result["receipt"])


if __name__ == "__main__":
    main()
