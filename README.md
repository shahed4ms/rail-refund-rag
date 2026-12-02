# Rail Refund RAG

A Python CLI for checking refund and exchange rules in a synthetic rail policy.
It retrieves the top-ranked passage using SQLite FTS5 and BM25, then assembles
an extractive answer that quotes the passage and cites its policy ID.

## Run locally

Requires Python 3.9+ with SQLite FTS5 enabled. No packages or API keys are needed.

```sh
python3 rag.py "When will my card refund appear?"
python3 -m unittest -v
```

Expected answer:

```text
Approved card refunds typically appear within five business days. [REF-04]
```

Edit `policy.txt` to try other sample rules. Each line holds a source ID,
a pipe, and one passage. The index is rebuilt from those rows on each query.

## Limitations

All policy data is fictional. The extractive answer stage uses no LLM.
Retrieval ranks lexical overlap, so unfamiliar synonyms can be missed and
loosely related terms can surface the wrong passage. The CLI abstains when
there are no term matches. It does not resolve conflicts across passages.

## Resume bullet

Built a Python policy QA CLI with SQLite FTS5/BM25 retrieval and traceable
passage citations. Tested ranked retrieval, no-match handling, and punctuation-only input.
