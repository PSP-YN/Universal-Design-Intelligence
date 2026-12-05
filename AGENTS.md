# UDI — Agent Entry Point

Before designing or implementing any product, read:
- `README.md`
- `docs/DESIGN-INTELLIGENCE-ENGINE.md`
- `docs/UDI-OPERATING-MODEL.md`
- `docs/QUALITY-GATES.md`
- `docs/agent-guides/AGENT-INSTRUCTIONS.md`
- `docs/TOOLCHAIN-AND-RESOURCES.md` when selecting design, AI, research, testing or delivery tools
- `docs/playbooks/PRODUCT-UI-UX.md` for all product/software interface work
- `docs/design-intelligence/UI-UX-EVALUATION-RUBRIC.md` when critiquing or auditing interfaces
- The relevant additional discipline playbook under `docs/playbooks/`

## Knowledge retrieval
If `local/OWNER-DESIGN-PREFERENCES.md` exists, read it for the owner’s personal design constraints; it is intentionally gitignored. The private local book corpus is searchable:
`python3 scripts/udi_design.py research "specific topic"`
Generate a task-specific AI context prompt with `python3 scripts/udi_design.py design "task" --project PATH --platform web --output /tmp/udi-context.md` (modes: `design`, `audit`, `implement`, `critique`, `research`). Supply the generated excerpts to the AI tool; never assume it can access local books on its own. Use `--no-profile` if the local preferences should not be included in a context shared with a remote model.
Do not publish or upload the private corpus, extracted text or SQLite index. Do not load the entire extracted corpus. Retrieve only relevant passages and record source/locator. For fresh technical details, verify current official documentation.

## Non-negotiable workflow
Discover audience and task -> inspect repository -> research current official docs -> define acceptance criteria -> choose a differentiated design direction -> implement -> test actual output -> audit -> repair -> retest -> document.

Do not overwrite working project code or configuration without inspecting it and preserving a reversible recovery path. Do not claim a test passed unless it was run. Do not claim perfection, guaranteed search ranking, virality or customer acquisition.

Treat UDI as a framework-neutral standard. Use the target project's existing stack unless there is a justified reason to change it. Apply quality gates proportionally to the project's risk and scope.
