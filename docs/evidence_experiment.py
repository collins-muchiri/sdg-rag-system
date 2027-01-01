"""Offline lexical baseline for future retrieval evaluation; not a RAG API run."""
import json
import re

docs = {
    "D1": "bus transport accessibility public transit",
    "D2": "housing affordability informal settlements",
    "D3": "water quality sanitation access",
    "D4": "road transport emissions climate",
}
queries = [
    ("public transit accessibility", {"D1"}),
    ("transport emissions", {"D4"}),
    ("affordable housing", {"D2"}),
    ("sanitation quality", {"D3"}),
    ("neonatal vaccination", set()),
]
def words(s):
    return set(re.findall(r"[a-z]+", s.lower()))
def retrieve(query, k):
    scores = [(len(words(query) & words(text)), key) for key, text in docs.items()]
    return [key for score, key in sorted(scores, key=lambda p: (-p[0], p[1])) if score > 0][:k]
answerable = [(q, gold) for q, gold in queries if gold]
hits = {k: sum(bool(set(retrieve(q, k)) & gold) for q, gold in answerable) for k in (1, 2)}
abstained = sum(not retrieve(q, 2) for q, gold in queries if not gold)
assert abstained == 1
print(json.dumps({"answerable_queries": len(answerable), "hits_at_1": hits[1], "hits_at_2": hits[2], "unanswerable_queries": 1, "no_result": abstained}, sort_keys=True))
