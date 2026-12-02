"""Answer questions using passages from a synthetic rail policy."""
import argparse
from pathlib import Path
import re
import sqlite3

POLICY = Path(__file__).with_name("policy.txt")
STOP = set("a an and are can do does for get how i is it me my of on the to what when where which who will with you".split())


def answer(question, policy=POLICY):
    terms = sorted(set(re.findall(r"[a-z0-9]+", question.lower())) - STOP)
    if not terms:
        return "No matching policy passage found."

    passages = [line.split("|", 1) for line in policy.read_text(encoding="utf-8").splitlines()
                if line.strip()]
    query = " OR ".join(f'"{term}"' for term in terms)
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE VIRTUAL TABLE passages USING fts5(source UNINDEXED, body, tokenize='porter unicode61')")
        db.executemany("INSERT INTO passages VALUES (?, ?)", passages)
        match = db.execute(
            "SELECT source, body FROM passages WHERE passages MATCH ? ORDER BY bm25(passages), rowid LIMIT 1",
            (query,),
        ).fetchone()
    finally:
        db.close()

    if match is None:
        return "No matching policy passage found."
    source, body = match
    return f"{body.strip()} [{source.strip()}]"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    print(answer(parser.parse_args().question))
