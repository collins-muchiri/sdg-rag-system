# SDG knowledge retrieval: establish a baseline before trusting semantic search

**Research case study | 1 January 2027 | Muchiri Collins Kamama**

**Evidence status:** Executed offline lexical baseline; live semantic retrieval and generation not evaluated. Independent portfolio work; no institutional endorsement or measured client benefit is implied.

## Research question

Does the SDG retrieval pipeline improve relevant-source recovery over a simple lexical baseline while refusing unsupported queries and preserving source provenance?

## Problem and significance

Researchers need relevant passages with verifiable sources rather than plausible ungrounded answers. A semantic search score alone is not evidence that an answer is supported.

## Methodology and comparison

Construct four short invented documents and five labelled queries, including one unsupported query. Rank by distinct matching tokens; break ties deterministically; abstain on zero overlap. Count hit@1 and hit@2 on answerable queries and no-result behaviour for the unsupported query. Freeze the corpus before later comparing semantic retrieval.

## Architecture and design decisions

Actual code: FastAPI search router -> Chroma persistent collection -> chunk text with filename, source and SDG metadata -> ranked response. The README also describes PostgreSQL/pgvector and API keys; actual vector module uses Chroma query_texts. Reference experiment uses only local lexical overlap.

## Reproducible experiment

Clone this repository, check out the commit containing this case study, use a clean Python 3.10+ environment, and run from the repository root. Python 3.11/3.12 or later compatible dependencies are recommended; the local SDG run used pandas 2.2.3 and the DQ run used openpyxl 3.1.5. All data used here are fictional. 

```bash
python docs/evidence_experiment.py
```

See [experiment source](evidence_experiment.py). Capture the output, dependency versions and commit SHA. Compare the JSON values with the baseline below; differences require investigation, not silent updating.

## Results and interpretation

The reference retrieved the labelled source at rank 1 for 4/4 answerable queries (4/4 at rank 2) and returned no result on 1/1 unsupported query. The tiny, easy corpus is a smoke test of the evaluation method, not a benchmark of the live vector model or generated answers.

Observed output, executed locally on 1 January 2027:

```json
{
  "answerable_queries": 4,
  "hits_at_1": 4,
  "hits_at_2": 4,
  "no_result": 1,
  "unanswerable_queries": 1
}
```

## Limitations and ethical boundaries

The corpus is intentionally small and lexical overlap is strong; metrics will not generalise. The search router appends SDG goal text to the query rather than visibly applying a metadata filter in the inspected path. Distance conversion and zero-distance handling need calibration. No API keys used, no live transport data, no generation or answer-faithfulness test.

## Improvement tracking

Create versioned 50+ source-grounded questions including ambiguity, unsupported questions and SDG filters; compare lexical vs vector retrieval using the identical corpus; assess citation correctness, retrieval recall, abstention and answer support independently. Confirm actual metadata filtering and vector backend configuration before exposure.

| ID | Indicator | Baseline (2027-01-01) | Proposed acceptance target | Next action |
|---|---|---|---|---|
| RAG-01 | Hit@1 on answerable queries | 4/4 lexical reference | Report lexical vs vector on held-out corpus | Expand labelled queries |
| RAG-02 | Unsupported query no-result | 1/1 lexical reference | Measure abstention and unsupported answers | Add hard negative questions |
| RAG-03 | Citation correctness | Not measured | Human review with evidence spans | Record source/chunk IDs and reviewer labels |

Maintain an evidence register for each change: issue ID, hypothesis, input fixture/version, commit SHA, baseline, proposed target, observed retest, delta, pass/fail, reviewer, evidence link, date and next decision. For missing baselines record “not measured,” never zero. Keep the baseline fixed until the change is assessed. Review each release and after an approved pilot; do not present targets as achieved outcomes.

## References and traceability

- [Search router](../src/api/routers/search.py)
- [Vector store](../src/core/vector_store.py)
- [NIST AI RMF generative AI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- [Repository README](../README.md)

The experiment is deliberately small and free to run. A reproducible synthetic result demonstrates a specific technical property, not an independently audited operational outcome.
