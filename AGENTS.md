# UDI — Knowledge Library Entry Point

UDI is a personal knowledge library for researching, designing, evaluating and improving the user's own software and creative projects. **Do not turn UDI into another application, SaaS product or dashboard.** Knowledge, source-backed synthesis, design reasoning, patterns, examples and practical reference material are the primary deliverables. Scripts, optional MCP/agent adapters, component packages, showcases and starter templates are secondary support assets.

Before adding or changing library content, read:
- `library/README.md`
- `library/INDEX.md`
- `library/EDITORIAL-QUALITY-STANDARD.md`
- `LIBRARY-MAP.md`
- `RESEARCH-SOURCES.md`
- `research/notes/CHAPTER-SYNTHESIS-COVERAGE.md`
- The relevant source-specific research note

## Knowledge retrieval
If `local/OWNER-DESIGN-PREFERENCES.md` exists, read it for the owner’s personal design constraints; it is intentionally gitignored. The private local book corpus is searchable:
`python3 scripts/udi_design.py research "specific topic"`
Generate a task-specific AI context prompt with `python3 scripts/udi_design.py design "task" --project PATH --platform web --output /tmp/udi-context.md` (modes: `design`, `audit`, `implement`, `critique`, `research`). Supply the generated excerpts to the AI tool; never assume it can access local books on its own. Use `--no-profile` if the local preferences should not be included in a context shared with a remote model.
Do not publish or upload the private corpus, extracted text or SQLite index. Do not load the entire extracted corpus. Retrieve only relevant passages and record source/locator. For fresh technical details, verify current official documentation.

## Non-negotiable workflow
Discover audience and task -> inspect repository -> research current official docs -> define acceptance criteria -> choose a differentiated design direction -> implement -> test actual output -> audit -> repair -> retest -> document.

Do not overwrite working project code or configuration without inspecting it and preserving a reversible recovery path. Do not claim a test passed unless it was run. Do not claim perfection, guaranteed search ranking, virality or customer acquisition.

Treat UDI as a framework-neutral standard. Use the target project's existing stack unless there is a justified reason to change it. Apply quality gates proportionally to the project's risk and scope.
