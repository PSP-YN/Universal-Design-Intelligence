# Applied UDI Pilot — ProcureProof Supplier Evidence Passport (2026-12-07)

## Decision

**The initial UDI workflow failed this real-project retrieval task. A targeted correction now returns 2/2 manually judged relevant passages for the same task.** This is a narrow, single-task retrieval-precision improvement, not proof that UDI improves implementation or user outcomes. The initial context pack supplied 12 weakly matched excerpts; the revised strict pack returns only the two passages that support status communication and information labeling. The corpus itself contains useful material; the earlier topic-routing and candidate-selection strategy failed to surface it reliably.

No product code was changed in this pilot. The ProcureProof repository was inspected read-only. No live supplier records, credentials, customer data, or production actions were accessed.

## Project and task under test

- **Project:** ProcureProof, local repository `/home/psp/projects/ProcureProof`.
- **Artifact:** Supplier evidence passport and the add/review evidence workflow in `src/app/page.tsx`.
- **Task:** Help an Indian MSME procurement user understand evidence type, issuer, reference number, validity/expiry, team review status, and the boundary between internal review and independent issuer verification. Avoid false trust, missed expiry and unsupported authenticity claims.
- **Observed implementation:** Next.js 16 / React 19 / TypeScript with Supabase. The README explicitly states that team review is not independent issuer authentication and that the product has not been validated with the owner's real supplier documents.
- **Scope boundary:** This is a code-and-source inspection, not a rendered UI audit, accessibility conformance test, participant study, or production acceptance test.

## Reproducible retrieval observations

### A. Initial task-specific UDI context pack

Generated with:

```bash
.venv-udi-mcp/bin/python scripts/udi_design.py audit \
  'Audit the supplier evidence passport workflow in ProcureProof: help an Indian MSME procurement user understand document type, issuer, reference, expiry, review status and the difference between team review and independent issuer verification. Prevent false trust, ambiguous status, missed expiry and unsupported authenticity claims. Identify UX, accessibility, interaction states and verification boundaries from the actual existing implementation.' \
  --project /home/psp/projects/ProcureProof --platform web --limit 12 \
  --no-profile --output /tmp/udi-procureproof-evidence-audit.md
```

- The pack selected broad topics: interaction, accessibility, visual, research, content and frontend.
- It returned 12 private-book excerpts.
- Manual relevance classification of the displayed excerpts: **0/12 directly supported a claim about supplier evidence, issuer verification, certificate validity or evidence review**. A small subset was adjacent (general interaction feedback, usability research or UX writing); most were unrelated to this task (for example, affordance examples, typography, grid/layout and generic responsive CSS).
- The pack's included operational synthesis notes did provide useful general rules about truthful status feedback, clear labels, error recovery and accessibility. Those notes are useful, but they do not make the mismatched private-book retrieval results relevant.

### B. Direct retrieval using the task's own vocabulary

Initial focused queries and outcomes:

| Query | Outcome | Relevance judgement |
|---|---|---|
| `supplier evidence review` | Partial-match fallback returned five passages | False positives: experience-mapping and bibliography/reference material |
| `certificate expiry status` | No results | Retrieval miss |
| `verification issuer authenticity` | No results | Retrieval miss |
| `document evidence review status` | Partial-match fallback returned passages | False positives: bibliography and generic document/review passages |
| `trust status error prevention` | No results | Retrieval miss |

Follow-up concept probes found better, but still general, evidence:

| Query | Source locator | What the inspected passage supports | Boundary |
|---|---|---|---|
| `status feedback` | *About Face*, PDF extraction locator 388 | Rich modeless feedback can communicate the status or attributes of an object/process without interruptive dialogs | General status communication; not certificate verification |
| `clear labels instructions` | *A Web for Everyone*, PDF extraction locator 202 | Labels, prompts, instructions and feedback should be informative, helpful and provided at the point of need | General content/interaction guidance |
| `error prevention recovery` | *A Web for Everyone*, PDF extraction locators 99 and 103 (partial match) | Design for contingencies; reduce harm and provide recovery when something goes wrong | General error prevention; not evidence lifecycle rules |
| `expiration date` | *Strategic Writing for UX*, PDF extraction locator 111 | An expiry-related notification should explain the consequence and what action the user can take | Analogy about payment-card expiry, not certificate or regulatory validity |

The focused probes demonstrate that useful material exists, but users currently need to know the right conceptual vocabulary and run multiple searches. The first-pass task pack did not reliably discover it.

## Actual project inspection — evidence and findings

Read `ProcureProof/README.md` and inspected `src/app/page.tsx` lines 49, 52–53, 69 and 75.

1. **Correct trust boundary already exists.** Upload feedback says upload is not verification. Adding evidence leaves it in `needs_review`. Reviewing an item reports that team review is not independent verification. The evidence-passport subtitle and footnote repeat that a team review does not prove authenticity or active GSTIN status. These are implemented safeguards, not proposed features.
2. **Status vocabulary remains potentially ambiguous.** The action is labelled `Reviewed`, but it writes the database state `accepted`; the table then renders `accepted` with the positive/good tag. The explanatory footnote is present, but a user scanning the row can interpret the positive status as supplier verification. This is a content/state-semantics risk, not proof that users have misunderstood it.
3. **Expiry is displayed but not operationalized in the inspected UI.** The table renders `valid_until` as a date or `—`; no expired/expiring-soon state, date-relative warning or explicit missing-expiry explanation is visible in this component. This may matter for evidence types that have an expiry date. No policy was found establishing that every evidence type must expire, so the UI must not invent a universal expiry requirement.
4. **Missing issuer/reference data is opaque.** Empty issuer and reference fields render as an em dash. The user cannot distinguish not supplied, not applicable or not yet checked from the table alone. The add-evidence form permits these fields to remain blank.
5. **Supplier-level status is deliberately conservative in the inspected code.** After either acceptance or rejection of an evidence record, the supplier's `evidence_status` is set to `manual_review`. This is consistent with the stated boundary that independent issuer verification has not occurred; do not “fix” this by equating team acceptance with verified supplier status.

These are static code observations. Visual prominence, keyboard/screen-reader behavior, real date edge cases, comprehension and task success have not been tested in a running browser with representative users.


## Retrieval correction and paired re-run (2026-12-07)

The initial run exposed a structural cause: audit/critique/implementation modes forcibly added six broad disciplines, and the retriever queried every default term in each discipline. Source preference could outrank passage relevance, and the function did not use the task's actual concepts to constrain the candidate set.

The retrieval path was corrected without adding a product feature:

- Audit, critique and implementation topic routing now keeps only task-triggered disciplines rather than force-injecting the full design set. The broad core remains available for general design mode, preserving existing design workflow expectations.
- Strict retrieval now searches only task-matched concepts and narrow, explicit aliases. For multi-concept retrieval it requires the concepts together rather than pooling unrelated single-term matches.
- Generic `accessibility` alone no longer retrieves arbitrary accessibility passages. A concrete subtopic (keyboard, screen reader, assistive technology, contrast, inclusive design or disability) is required.
- Strict retrieval returns at most one passage per selected discipline, suppresses appendix material unless standards/regulatory research is requested, and prioritizes multi-concept coverage. Legacy non-strict research retrieval retains domain-source preferences.
- Added regression tests for strict topic selection, appendix suppression, quota-filling distractors and the ProcureProof gold set.

### Re-run result

The exact same ProcureProof task now returns **2 passages**, both manually inspected and directly applicable:

| Source | Locator | Why it is relevant |
|---|---|---|
| *About Face*, `About_Face_The_Essentials_of_Interact...pdf` | 388 | The full passage explains rich modeless feedback and explicitly connects persistent feedback with communicating application/object status and attributes. |
| *Strategic Writing for UX*, `Strategic Writing for UX...pdf` | 81 | The full passage defines labels as a way to reduce the effort required to understand information-dense experiences and says labels can indicate status, progress, quantity or units. |

**Manual relevance judgement: 2/2 directly relevant in the revised pack, versus 0/12 in the initial pack's displayed-snippet review.** This is a promising single-task retrieval-precision improvement, not a blinded evaluation or proof of general retrieval quality. It is not a paired project-outcome experiment. The first result supports status communication; the second supports field/metadata labeling. Neither supports issuer authenticity or certificate-expiry policy.

The broad accessibility mention is deliberately withheld because the task did not specify a concrete accessibility barrier or criterion. The content synthesis notes remain available, but the book retriever now avoids padding the evidence section with generic accessibility references and appendices.

Private regression gold set: `benchmarks/applied_project_cases.json`. The local-index test checks that the exact two manually inspected source/locator pairs are returned and that weakly related passages are not substituted.


## Cross-project retrieval expansion — three real projects (2026-12-07)

The gold set was expanded beyond ProcureProof to test whether strict retrieval can support different project artifacts without confusing the artifact type or filling packs with unrelated engineering/UI passages.

### JanaSetu AI — scheme result provenance and preliminary eligibility

**Project evidence inspected:** `JanaSetu-AI-audit-20261124/app/app/page.tsx` lines 1384–1413 and 1284–1290; `docs/data-provenance.md`; `docs/source-verification-and-freshness.md`.

The scheme card maps record kind and review state to separate status labels, uses a preliminary disclaimer when the scheme version is not approved, exposes source name and official source link, and displays source period and checked date. Budget-line-item leads and catalogue-only records have separate explanatory text. The checklist explicitly says preparation is not an eligibility decision and has not been submitted. These are static code/document observations; Kannada/English translation completeness, visual interpretation and citizen comprehension were not tested.

**Strict UDI result: 2/2 relevant.**
- *About Face*, locator 388 — persistent modeless feedback supports visible, non-interruptive communication of status and object attributes.
- *Strategic Writing for UX*, locator 81 — specific labels reduce interpretation effort in information-dense experiences.

These passages support how to present statuses and labels. They do not establish government approval, eligibility rules, source freshness policy or legal compliance. Those claims must remain grounded in JanaSetu's approved data-provenance policy and current official sources. One visual hypothesis remains for later user testing: the `ShieldCheck` icon is used alongside multiple record states, including states that are not independently verified. The accompanying text is differentiated, so this is not yet a confirmed usability defect.

### CrewForge — two-minute walkthrough, captions and evidence alignment

**Project evidence inspected:** `CrewForge-Submission/deliverables/video_script_2min.md`; `deliverables/segments.json`; `deliverables/CrewForge-2min-Walkthrough.mp4`; `worktree/docs/performance.md`. The MP4 was inspected via metadata and a six-frame contact sheet; a full frame-by-frame audit was not performed.

The sampled race-proof frame clearly shows the intended simulation: 50 pending requests, 50 concurrent approvals, one accepted, 49 rejected, two memberships and one acceptance audit event. The video is 118.08 seconds and 1280×720 (720p), with H.264 video and AAC audio.

The artifact inspection found concrete evidence-alignment issues:

1. `video_script_2min.md` line 3 describes a 1080p recording, while the delivered MP4 is 1280×720.
2. The script line 12 states 97.84 requests/second and 11.01 ms p95. `segments.json` repeats 11.01 ms p95. The sampled performance frame visibly shows 97.43 requests/second and 20.92 ms p95, matching the older baseline in `worktree/docs/performance.md` lines 20 and 24. The same report's latest corrected-seed CI run records 98.43 requests/second and 10.23 ms p95 (lines 47 and 51). The narration, overlay manifest and latest evidence therefore do not agree. The video should identify one specific run and use its exact dataset, workload and figures.
3. No standalone `.srt`, `.vtt` or transcript file was found under `deliverables`; the MP4 has no separate subtitle stream. No captions were visible in the six sampled frames. Burned-in captions elsewhere in the video are not ruled out by this sample.

**Strict UDI result: 2/2 relevant.**
- *Inclusive Design for a Digital World*, locator 548 — caption accuracy, human review, contrast, font size, simple styling, logical line breaks and moving captions away from important visuals.
- *Inclusive Design for a Digital World*, locator 401 — customizable caption/subtitle presentation, safe zones, avoiding crowding and allowing space for audio description.

These are directly relevant to the caption and legibility portion of the task. They do not validate concurrency claims, benchmark figures, release status or video resolution; those were checked against the actual project artifacts. The UDI artifact router was also corrected so a video about a race condition is classified as a video task rather than automatically pulling a software-implementation workflow. Generic UI-label passages were excluded from the media retrieval pack.

### Three-task scorecard

| Real project task | Initial pack | Revised strict pack | Manually judged relevant | Unique evidence pairs |
|---|---:|---:|---:|---:|
| ProcureProof — supplier evidence passport | 12 | 2 | 2/2 | 2 |
| JanaSetu AI — scheme result provenance | Not run | 2 | 2/2 | 2 (same status/label passages as ProcureProof) |
| CrewForge — video captions/evidence alignment | Initial exploratory pack included weak generic UI material | 2 | 2/2 | 2 |
| **Total** | **One legacy pack: 12** | **6** | **6/6** | **4 unique source/locator pairs** |

The private gold set is maintained in `benchmarks/applied_project_cases.json`. A local-index regression test now checks all three tasks. This is a small, manually judged pilot: the first two tasks reuse the same two status/label passages, so it is not six independent source discoveries. The CrewForge task demonstrates a distinct media-accessibility evidence path.

### Broad-baseline comparison (same local corpus snapshot)

Ran `python3 scripts/evaluate_applied_retrieval.py` against all three manually judged task gold sets. The baseline is a **reconstructed broad non-strict route**: current non-strict retrieval with the six legacy core design disciplines force-added. It is not a frozen checkout of the old source revision; interpret it as a controlled broad-routing comparison, not an exact historical binary comparison.

| Project | Broad baseline | Strict task-matched | Relative precision / gold recall |
|---|---:|---:|---:|
| ProcureProof | 0/12 relevant | 2/2 relevant | 0.00 / 0.00 → 1.00 / 1.00 |
| JanaSetu AI | 0/12 relevant | 2/2 relevant | 0.00 / 0.00 → 1.00 / 1.00 |
| CrewForge | 0/8 relevant | 2/2 relevant | 0.00 / 0.00 → 1.00 / 1.00 |
| **Total** | **0/32** | **6/6** | **0.00 → 1.00** |

Precision is relevant hits divided by returned passages; gold recall is relevant gold pairs found divided by the two manually selected gold pairs per task. The gold sets are small and not exhaustive, so 1.00 does not mean the system found every relevant passage in the library. The broad baseline's source and topic set was reconstructed, not loaded from a frozen pre-change revision. The evaluation script, private gold file and source index are local-only.

### Retrieval routing corrections included in this checkpoint

- Audit/critique/implementation modes no longer force all six broad design disciplines into each context pack.
- Strict retrieval uses task-matched concepts, tries a combined concept query first, and falls back to individual task-matched concepts only when no passage covers the full set. Candidates are ranked by concept coverage; strict packs are capped at one passage per discipline.
- Generic terms such as `decision` no longer trigger behavioral-design retrieval in a task about a government decision.
- Video tasks take precedence over incidental software-domain terms such as race condition/concurrent approvals unless code implementation is explicitly requested.
- Media routing now recognizes captions, subtitles, narration and audio description, selects the motion/audio playbooks, and avoids generic UI/frontend retrieval when the task is a video deliverable.
- `performance` alone no longer routes a task to frontend engineering; web performance and Web Vitals remain explicit triggers.
- Strict retrieval suppresses appendix passages unless standards or regulatory research is explicitly requested.

### What is and is not demonstrated

The three-task pilot and reconstructed broad-baseline comparison support a narrow claim: strict topic routing and task-matched retrieval substantially improved gold-set relevance for these three manually inspected tasks (0/32 broad results vs 6/6 strict results). It does **not** establish better project outcomes causally, general retrieval precision across the full library, better user comprehension, legal correctness or accessibility conformance. The CrewForge audit found factual mismatches through direct project-file and video inspection; the retrieved books specifically informed caption guidance, not benchmark verification.

## What the evidence says — and does not say

- *About Face*, PDF extraction locator 388, supports persistent, non-interruptive status information. The local locator is an extraction page index, not guaranteed to equal the printed page.
- *A Web for Everyone*, PDF extraction locator 202, supports helpful labels/instructions and placing guidance where it is needed.
- *A Web for Everyone*, PDF extraction locators 99/103, supports error prevention and recovery; the search path was partial-match and the exact source passage must be rechecked before a high-stakes claim.
- *Strategic Writing for UX*, PDF extraction locator 111, provides an expiry-notification analogy, not a rule for supplier certificates.
- UDI operational principles P07/P08 require truthful, perceivable status feedback and recovery. These are practitioner synthesis rules, not a legal requirement for supplier verification.
- No source retrieved in this pilot establishes legal requirements for GST, PAN, Udyam or quality-certificate verification. Those require current official issuer/regulator sources and project-specific legal review; the book corpus is not an authority for live registry status.

## Evaluation scorecard

| Dimension | Result | Evidence |
|---|---|---|
| Direct task relevance — initial pack | **Fail** | 0/12 directly relevant by manual inspection of displayed excerpts |
| Direct task relevance — revised strict pack | **Promising pilot result** | 2/2 directly relevant; full passages inspected and source locators recorded |
| Discovery of adjacent interaction guidance | Partial | Focused queries found status, labels and recovery passages |
| Claim-level source verification | Partial | Four locator passages inspected; partial-match locators need further source validation |
| Project-grounded observations | Pass for static inspection | Actual README and component implementation read with line references |
| Evidence of improved implementation outcome | **Not measured** | No baseline/UDI paired implementation, human scoring or task testing |
| Evidence of improved user outcome | **Not measured** | No participants or real supplier records |

**Verdict:** The corrected retriever shows a measurable relevance improvement on this one task (2/2 versus 0/12), but the pilot still does not support a claim that UDI improved ProcureProof's design or user outcome. The remaining question is whether the precision improvement generalizes to other real project tasks without suppressing useful evidence.

## Paired design-decision trial completed

The next checkpoint used the exact committed baseline source at Git revision `4a76318` rather than the reconstructed broad route. On the same ProcureProof task and corpus, the committed baseline returned 0/2 selected gold passages (12 total), while strict UDI returned 2/2 (2 total). Both conditions inspected the same read-only project snapshot. The UDI-assisted decision was to present **Team reviewed** separately from **Issuer verification: Not checked**, and to define expiry semantics before adding an expired state. The project issue itself was visible from code under both conditions; the improvement is in evidence relevance and decision rationale, not proven discovery or outcome lift. Full protocol, source paths, scorecard and limitations: `docs/validation/PAIRED-DESIGN-DECISION-TRIAL-PROCUREPROOF-2026-12-07.md`.

## Next corrective checkpoint

1. Obtain independent human review of the paired trial and proposed status semantics.
2. Run a second paired trial on a different project/task, using an exact committed baseline, frozen task and corpus, explicit acceptance criteria and independent scoring if available.
3. Only then consider a cross-task decision-quality claim. Implementation usefulness and user comprehension still require actual implementation checks and representative user/task evaluation.
4. Keep project-specific validation separate: citizen comprehension and localization for JanaSetu; issuer/expiry interpretation for ProcureProof; frame-by-frame caption, audio and claim alignment for CrewForge.
5. Do not claim causal improvement in implementation or user outcomes from retrieval relevance alone.
## Reproduction and limitations

- Project inspected read-only; no source code, database, environment file or production data changed.
- UDI context generated with the command above; direct search commands and outcomes are tabulated here.
- The excerpt relevance count is a manual judgement over displayed snippets, not a statistically representative evaluation. A passage may contain relevant context outside its snippet; any such claim requires reopening and reviewing the full source passage.
- The pilot is one project task on one local corpus and cannot establish general UDI performance.

## UDI repository verification after recording the pilot

- Unit tests: **106 passed** (`python -W error::ResourceWarning -m unittest discover -s scripts/tests -q`). Two expected negative-path tool diagnostics were printed by tests; the suite exited successfully.
- Review manifest: **311 rows / 24 source works**, check passed.
- Markdown links: **170 files / 194 local links / 0 errors**.
- Library references: **0 errors**.
- Source corpus: **24 sources / 2,445,549 extracted words / 11,288 passages / 271 chapter locators / 0 missing files**.
- SQLite integrity: `ok`.
- `git diff --check`: passed.

These checks establish repository consistency only. They do not establish the correctness of every research claim or the usability/accessibility of ProcureProof.
