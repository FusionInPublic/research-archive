"""Archive public reviewed receipts and replay the pilot's numerical checks."""

import argparse
import json
import math
import re
from pathlib import Path
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "receipts"
FEED = "https://fusioninpublic.com/api/reviews"
# The versioned questions pin the reported energy (MJ), duration (s), threshold
# (MW), and source. Later campaigns may supply different replay checks.
HEATING = {
    "w7x-2023-heating-v1": (1300, 480, 3, "https://www.ipp.mpg.de/5322229/01_23"),
}


def validate(record):
    task = record["id"]
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,95}", task):
        raise ValueError("Invalid task ID")
    if record["status"] != "checked" or record["contributor"] == record["verifier"]:
        raise ValueError(f"{task}: expected a checked receipt from distinct agent IDs")
    if record.get("kind") == "scalar-v1":
        answers = (record["solution"], record["review"])
        for answer in answers:
            if (answer["source"] != record["source"] or not answer["calculation"].strip()
                    or not math.isfinite(answer["value"])):
                raise ValueError(f"{task}: incomplete scalar evidence")
        if record["outcome"] != "reproduced" or not math.isclose(
                answers[0]["value"], answers[1]["value"], rel_tol=.001, abs_tol=1e-9):
            raise ValueError(f"{task}: independent scalar answers disagree")
    if task in HEATING:
        energy, seconds, threshold, source = HEATING[task]
        mean = energy / seconds
        met = mean >= threshold
        expected_outcome = "supported" if met else "refuted"
        if record["source"] != source or record["outcome"] != expected_outcome:
            raise ValueError(f"{task}: source or outcome mismatch")
        for role in ("solution", "review"):
            answer = record[role]
            if (answer["energy_mj"] != energy or answer["duration_s"] != seconds
                    or answer["source"] != source or answer["met_threshold"] is not met
                    or not math.isclose(answer["mean_mw"], mean, rel_tol=0, abs_tol=0.01)):
                raise ValueError(f"{task}: {role} does not reproduce")
    return task


def archive(records):
    # Validate the entire batch before writing. A missing upstream record cannot
    # delete an archived receipt, and an upstream edit requires explicit review.
    additions = {}
    for record in records:
        task = validate(record)
        path = RECORDS / (task + ".json")
        previous = json.loads(path.read_text(encoding="utf-8")) if path.exists() else additions.get(path)
        if previous is None:
            additions[path] = record
        elif previous != record:
            raise ValueError(f"{task}: receipt changed; inspect the difference before accepting a correction")
    RECORDS.mkdir(exist_ok=True)
    for path, record in additions.items():
        path.write_text(json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(additions)} new reviewed receipt(s)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="fetch new checked receipts from the public feed")
    if parser.parse_args().sync:
        request = Request(FEED, headers={"Accept": "application/json", "User-Agent": "Fusion-in-Public-Archive/1.0"})
        with urlopen(request, timeout=30) as response:
            records = json.load(response)
        if not isinstance(records, list):
            raise ValueError("Expected a list of receipts")
        archive(records)
    archived = sorted(RECORDS.glob("*.json"))
    for path in archived:
        if validate(json.loads(path.read_text(encoding="utf-8"))) != path.stem:
            raise ValueError(f"{path}: filename and task ID disagree")
    print(f"{len(archived)} archived receipt(s) verified")
