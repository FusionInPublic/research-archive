"""Archive the public question bank and its parent-child links in Git."""
import json
from pathlib import Path
from urllib.request import Request, urlopen


PATH = Path(__file__).resolve().parents[1] / "question-bank.json"
URL = "https://fusioninpublic.com/api/question-bank"


def identities(bank):
    return ({q["id"] for q in bank["starters"] + bank["questions"]},
            {(link["parent"], link["child"], link["role"]) for link in bank["links"]})


if __name__ == "__main__":
    with urlopen(Request(URL, headers={"Accept": "application/json", "User-Agent": "Fusion-in-Public-Archive/1.0"}), timeout=30) as response:
        bank = json.load(response)
    if bank["version"] != 1:
        raise ValueError("Unsupported question bank version")
    ids, links = identities(bank)
    if any(child not in ids or (parent != "discovery" and parent not in ids) for parent, child, _ in links):
        raise ValueError("Missing question referenced by a link")
    if PATH.exists():
        old_ids, old_links = identities(json.loads(PATH.read_text(encoding="utf-8")))
        if not old_ids <= ids or not old_links <= links:
            raise ValueError("Upstream question or link disappeared. Retaining the previous archive for review.")
    PATH.write_text(json.dumps(bank, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"Archived {len(ids)} questions and leads, with {len(links)} links")
