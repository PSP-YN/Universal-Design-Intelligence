# UDI Owner Acceptance Test

UDI is a personal knowledge library. Its primary acceptance target is whether its owner can find, evaluate, and apply reliable design knowledge to real projects without having to understand the repository internals.

## Test environment

Record date, OS, browser, device, terminal, repository revision, and whether the test used the GitHub reading view or local checkout. Do not record personal credentials or private project data.

## Task scenarios

| ID | Owner task | Expected result | Evidence to capture |
|---|---|---|---|
| UDI-01 | Start at the repository README and find guidance for a visual hierarchy problem | The library index exposes the visual hierarchy guide with a clear path from README | URL/path and time-to-find |
| UDI-02 | Find a reliable source for keyboard accessibility and interaction states | The user reaches the relevant field guide and can identify its source references and evidence limits | Note path, source title and locator type |
| UDI-03 | Generate task-specific design context for a current project | The CLI returns bounded, relevant evidence and applicable synthesis notes without requiring profile data | Command, output, selected sources, warnings |
| UDI-04 | Verify a retrieved source locator | The locator resolves to the correct PDF physical page, printed page, OCR page, or EPUB section without conflating types | Source filename, locator, page/section check |
| UDI-05 | Add a new knowledge entry | The template prompts for applicability, counterexamples, validation, uncertainty and source traceability | Completed entry and editorial review |

## Pass criteria

- All five tasks are completed without undocumented workarounds.
- No broken internal link blocks navigation.
- The context generator includes relevant sources and does not silently fabricate citations.
- The user can distinguish evidence, synthesis, recommendation, and uncertainty.
- A failed or ambiguous source lookup is surfaced rather than represented as verified.

## Session record

| ID | Result (pass/fail/not run) | Evidence | Issue / follow-up |
|---|---|---|---|
| UDI-01 | Not run | | |
| UDI-02 | Not run | | |
| UDI-03 | Not run | | |
| UDI-04 | Not run | | |
| UDI-05 | Not run | | |

Do not mark owner acceptance complete until the owner executes and records the tasks. Automated repository tests are not a substitute for this session.


## Maintainer smoke-test record (not owner/user acceptance)

A local maintainer smoke test was executed against the connected workstation on 2026-12-06:

| ID | Maintainer check | Result | Evidence |
|---|---|---|---|
| UDI-01 | README/index navigation | Pass | 59 relative Markdown links audited across 13 core files; no missing targets |
| UDI-02 | Find keyboard/accessibility guidance | Pass | Local FTS search returned source-located keyboard and accessibility passages |
| UDI-03 | Generate task-specific design context | Pass | CLI produced a 3,689-word context pack with six retrieved source passages |
| UDI-04 | Verify source locators | Pass, sampled | Mom Test chapter starts and Refactoring UI image/empty-state pages checked against the local PDF text layer |
| UDI-05 | Inspect new-entry template | Pass | Required evidence, validation, alternatives, source and uncertainty sections are present |

This is a maintainer smoke test on one workstation. It is not a participant study, does not replace the owner's own acceptance session, and does not establish physical-device or assistive-technology compatibility.
