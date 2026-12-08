# UDI Retrieval Quality Benchmark — 2026-12-06

## Purpose

Measure whether the revised local search returns manually judged relevant passages more reliably than the repository's pre-change search implementation. This is a retrieval-quality benchmark, not a project-outcome or user-study result.

## Method

- Corpus: the owner's existing private local SQLite FTS5 index; 11,288 passages across 24 source works.
- Queries: 11 representative research tasks covering accessibility, typography, grids, user research, content design, performance, offline data systems, color communication, interaction patterns, empty states and form validation.
- Gold labels: manually judged source/locator pairs based on inspected result passages and snippets. The gold set is intentionally small and should be expanded only after checking the underlying source passages.
- Cutoff: top 5 results.
- Baseline: `HEAD:scripts/search_knowledge.py` before the current retrieval changes.
- Current: revised fallback matching plus removal of clear contents/index pages from result candidates.
- Same private corpus snapshot and identical queries used for both implementations.

## Results

| Metric | Baseline | Revised | Change |
|---|---:|---:|---:|
| Hit@5 | 81.82% | **100.00%** | +18.18 pp |
| MRR | 0.7576 | **1.0000** | +0.2424 |
| Mean nDCG@5 | 0.7563 | **0.9817** | +0.2254 |
| No-result rate | 9.09% | **0.00%** | -9.09 pp |
| All-terms search path rate | 90.91% | 81.82% | -9.09 pp |
| Partial-match fallback rate | 0.00% | 18.18% | +18.18 pp |

The lower exact-match rate is expected: two queries that previously returned no relevant results now recover relevant passages through the explicitly labelled partial-match path. Fallback results remain lower-confidence and must be checked against the source.

## Changes under test

1. Preserve strict all-term matching as the first attempt.
2. If exact matching returns no usable passages, use a bounded fallback requiring at least two matching terms for a three-term query, or three terms for queries with four or more unique terms.
3. Label fallback results as `partial_terms`; CLI output warns users to verify source passages.
4. Filter obvious table-of-contents and back-of-book index pages using structural heuristics so navigation references do not outrank substantive passages.
5. Keep source filtering and source/locator deduplication; add regression tests for each behavior.

## Limitations

- Eleven queries are a pilot set, not a statistically representative sample of all UDI tasks or all 24 sources.
- Gold labels were judged at passage/snippet and locator level. They are not a substitute for claim-level editorial review of the full source pages.
- The contents/index classifier is heuristic. It needs adversarial tests against structured prose, numbered lists, glossaries and books with unusual layouts.
- BM25 is still lexical. Synonyms, concept-level matching, multilingual queries, OCR errors and query reformulation are not comprehensively evaluated.
- No claim is made about model output quality, task completion, rework, project defects, or time saved.

## Reproduction

On the owner's machine, where the private corpus index exists:

```bash
python3 scripts/benchmark_retrieval.py
python3 -m unittest scripts.tests.test_search_knowledge -v
```

The case file `benchmarks/retrieval_cases.json` is intentionally local and ignored by Git because its gold labels expose private source filenames and locators. The benchmark script and methodology can be shared; the private case file and corpus must not be committed.

## Verdict

**Retrieval quality improved on this 11-query pilot set.** Before broadening the claim, expand the gold set, inspect full source passages for every expected result, add negative/adversarial queries, and evaluate precision as well as recall. Project-outcome improvement remains unproven and requires controlled paired project trials with human acceptance scoring.
