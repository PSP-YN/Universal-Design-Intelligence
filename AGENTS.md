# UDI — Agent Entry Point

Before designing or implementing any product, read:
- `README.md`
- `docs/UDI-OPERATING-MODEL.md`
- `docs/QUALITY-GATES.md`
- `docs/agent-guides/AGENT-INSTRUCTIONS.md`
- `docs/TOOLCHAIN-AND-RESOURCES.md` when selecting design, AI, research, testing or delivery tools
- The relevant discipline playbook under `docs/playbooks/`

## Knowledge retrieval
The local book corpus is searchable:
`python3 scripts/search_knowledge.py "specific topic"`
Do not load the entire extracted corpus. Retrieve only relevant passages and record source/locator. For fresh technical details, verify current official documentation.

## Non-negotiable workflow
Discover audience and task -> inspect repository -> research current official docs -> define acceptance criteria -> choose a differentiated design direction -> implement -> test actual output -> audit -> repair -> retest -> document.

Do not overwrite working project code or configuration without inspecting it and preserving a reversible recovery path. Do not claim a test passed unless it was run. Do not claim perfection, guaranteed search ranking, virality or customer acquisition.

Treat UDI as a framework-neutral standard. Use the target project's existing stack unless there is a justified reason to change it. Apply quality gates proportionally to the project's risk and scope.
