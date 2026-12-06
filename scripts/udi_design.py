#!/usr/bin/env python3
"""Retrieve source-located evidence and build task-specific briefs from UDI's design knowledge library."""
from __future__ import annotations
import argparse
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "research" / "udi-knowledge.sqlite3"
OWNER_PROFILE = ROOT / "local" / "OWNER-DESIGN-PREFERENCES.md"
TOPICS = {
    "research": ["interview", "observation", "usability", "research", "hypothesis", "field study"],
    "interaction": ["affordance", "feedback", "mental model", "mapping", "constraint", "navigation"],
    "visual": ["typography", "hierarchy", "contrast", "spacing", "grid", "color", "composition"],
    "accessibility": ["inclusive design", "accessibility", "disability", "keyboard", "contrast", "cognitive accessibility"],
    "content": ["content design", "microcopy", "voice", "UX writing", "error message", "empty state"],
    "behavior": ["choice architecture", "nudge", "behavior", "decision", "ethics", "motivation"],
    "frontend": ["responsive design", "CSS layout", "React", "CSS", "web performance", "interface", "mobile-first"],
    "journey": ["journey mapping", "experience mapping", "service blueprint", "storyboard", "touchpoint"],
    "architecture": ["data model", "reliability", "consistency", "replication", "failure handling", "schema"],
    "engineering": ["types", "type system", "generics", "dependent types", "type families", "TypeScript", "component API"],
    "brand": ["brand identity", "visual identity", "logo system", "brand architecture", "positioning"],
    "graphic": ["graphic design", "poster", "infographic", "social card", "editorial layout"],
    "presentation": ["pitch deck", "presentation design", "slide design", "data storytelling", "speaker notes"],
    "motion": ["motion design", "animation", "reduced motion", "motion graphics", "transition"],
    "audio": ["audio production", "voiceover", "sound design", "mixing", "audio accessibility"],
    "illustration": ["illustration", "iconography", "image direction", "image licensing", "alt text"],
    "social": ["social publishing", "social media strategy", "content calendar", "platform publishing", "engagement measurement"],
}
TRIGGERS = {
    "research": ("research", "interview", "observe", "observation", "usability", "test users", "persona", "validate", "discovery", "contextual inquiry", "field study", "user research"),
    "interaction": ("interaction", "flow", "navigation", "form", "dialog", "menu", "feedback", "onboarding", "dashboard", "app", "interface", "ui", "ux", "pattern", "patterns", "prototype", "prototyping", "component", "components", "design system", "figma"),
    "visual": ("visual", "design", "layout", "dashboard", "typography", "color", "colour", "grid", "brand", "landing page", "ui", "interface"),
    "accessibility": ("accessibility", "accessible", "inclusive", "wcag", "keyboard", "screen reader", "contrast", "disability"),
    "content": ("content", "copy", "microcopy", "writing", "label", "error message", "empty state", "onboarding", "form"),
    "behavior": ("behavior", "behaviour", "nudge", "motivation", "conversion", "decision", "choice"),
    "frontend": ("web", "mobile", "responsive", "react", "css", "html", "forms", "form", "frontend", "front-end", "performance", "dashboard", "app", "interface", "grid", "flexbox"),
    "journey": ("journey", "service blueprint", "touchpoint", "experience map", "storyboard", "user flow"),
    "architecture": ("architecture", "data model", "database", "reliability", "consistency", "offline", "latency", "replication"),
    "engineering": ("typescript", "haskell", "type system", "type-level", "types", "generics", "component api", "component library", "design tokens", "react component"),
    "brand": ("brand", "branding", "visual identity", "logo system", "brand architecture", "brand guidelines"),
    "graphic": ("graphic design", "poster", "infographic", "social card", "editorial layout", "thumbnail design"),
    "presentation": ("pitch deck", "presentation", "slide design", "data storytelling", "speaker notes"),
    "motion": ("motion design", "animation", "motion graphics", "reduced motion", "animated transition"),
    "audio": ("audio", "voiceover", "voice over", "sound design", "podcast", "audio mixing", "narration"),
    "illustration": ("illustration", "iconography", "icon system", "image direction", "image licensing", "art direction"),
    "social": ("social media", "social publishing", "content calendar", "platform publishing", "social analytics", "reel publishing"),
}

RESEARCH_NOTE_FILES = {
    "interaction": "INTERACTION-CHAPTER-NOTES.md",
    "visual": "REFRACTORING-UI-CHAPTER-NOTES.md",
    "accessibility": "ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md",
    "frontend": "ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md",
    "content": "RESEARCH-AND-CONTENT-CHAPTER-NOTES.md",
    "research": "PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md",
    "journey": "RESEARCH-AND-CONTENT-CHAPTER-NOTES.md",
}
PLAYBOOK_FILES = {
    "brand": "BRAND-IDENTITY-SYSTEMS.md",
    "graphic": "GRAPHIC-DESIGN-AND-STATIC-ASSETS.md",
    "presentation": "PRESENTATION-AND-PITCH-DECK-DESIGN.md",
    "motion": "MOTION-DESIGN-AND-ANIMATION.md",
    "audio": "AUDIO-VOICE-AND-SOUND-DESIGN.md",
    "illustration": "ILLUSTRATION-ICONOGRAPHY-AND-IMAGE-DIRECTION.md",
    "social": "SOCIAL-PUBLISHING-AND-MEASUREMENT.md",
}
CURRENT_ACCESSIBILITY_NOTE = "RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md"
CURRENT_FRONTEND_NOTE = "CURRENT-FRONTEND-STANDARDS-CROSSCHECK.md"
CURRENT_CSS_NOTE = "CURRENT-CSS-STANDARDS-CROSSCHECK.md"
USER_RESEARCH_NOTE = "USER-RESEARCH-METHODS-CHAPTER-NOTES.md"
INTERFACE_PATTERNS_NOTE = "INTERFACE-PATTERNS-AND-PROTOTYPING-CHAPTER-NOTES.md"
FRONTEND_FOUNDATIONS_NOTE = "FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md"
NOTE_CHAR_BUDGET = 20000
NOTE_FILE_LIMIT = 5

PREFERRED_SOURCES = {
    "research": ["Observing_the_user_experience", "The_Mom_Test", "Lean_UX", "Mapping Experiences", "About_Face"],
    "interaction": ["The_Design_of_Everyday_Things", "About_Face", "Designing_User_Interfaces", "Dont_Make_Me_Think"],
    "visual": ["Refactoring_UI", "Thinking_with_Type_A_Critical", "The_Elements_of_Typographic", "Grid_systems", "Making_and_Breaking_the_Grid"],
    "accessibility": ["A_Web_for_Everyone", "Inclusive Design for a Digital World"],
    "content": ["Content Design", "Strategic Writing for UX", "Dont_Make_Me_Think"],
    "behavior": ["Nudge"],
    "frontend": ["CSS_The_Definitive_Guide", "Learning_React", "HTML_CSS_QuickStart", "Web_Performance_in_Action"],
    "journey": ["Mapping Experiences", "Observing_the_user_experience", "Lean_UX"],
    "architecture": ["Designing_Data_Intensive_Applications", "Learning_React", "CSS_The_Definitive_Guide"],
    "engineering": ["Thinking_with_Types", "Learning_React"],
}

MODES = {
    "design": "Create an end-to-end, artifact-specific production brief. Choose only the disciplines relevant to the requested output.",
    "audit": "Audit the existing requested artifact or workflow against its purpose, audience, constraints and relevant quality criteria. Prioritize defects by impact and evidence.",
    "implement": "Inspect the existing project and produce or implement the approved artifact in its appropriate tools and existing stack. Preserve working assets/configuration and make interactive controls functional where applicable.",
    "critique": "Critique the actual requested artifact (rendered interface, video, slides, brand assets or other output). Separate objective defects, evidence-backed recommendations and subjective direction choices. Provide prioritized, actionable fixes.",
    "research": "Research this design/UX topic using the local book corpus. Synthesize across sources, retain source locators and clearly label gaps or conflicting guidance.",
}
BASE = """You are using the user's personal Universal Design Intelligence (UDI): a local-first project intelligence workbench backed by a private research library. Its job is to turn a real project brief into evidence-backed decisions, a usable production plan, implementation/creation support and verifiable quality checks. It is not a SaaS product, generic template generator or autonomous replacement for the project owner.

NON-NEGOTIABLES
- Read the supplied project files and inspect the current implementation before changing anything.
- Apply relevant original operational rules from `research/notes/OPERATIONAL-DESIGN-PRINCIPLES.md` and the task-specific source-synthesis notes included below; retrieve cited local passages for the actual task and preserve source locators.
- Use the book-to-domain map and EPUB section index to select the right evidence. Do not dump all 24 books into context or let an unrelated specialist book steer visual design.
- Use the private corpus by domain: research, interaction, visual craft, accessibility, content, behavior, journeys, CSS/React, performance and system correctness. Do not force irrelevant engineering or architecture books into visual design decisions.
- Start from the real user, context, task and constraints. Never invent user research, analytics, personas, testimonials or product facts.
- Distinguish evidence, assumptions, hypotheses and project decisions.
- Produce a differentiated, coherent visual direction with explicit rationale; do not default to generic SaaS styling.
- Select disciplines by requested artifact. Software needs product framing, IA, interaction, visual system, implementation, accessibility, performance and states. Media needs audience promise, narrative, script/storyboard, shot/edit plan, typography, sound, captions, rights and platform delivery. Presentations need an evidence-led argument, slide narrative, visual/data design, speaker notes and rehearsal. Brand/graphic work needs positioning, identity logic, composition, typography, asset rules, usage and rights. Do not force software UX requirements into media or vice versa.
- For interactive software, design loading, empty, error, success, disabled, permission, offline and destructive-action states where relevant; prefer semantic HTML/native controls and verify keyboard, focus, touch and screen-reader behavior.
- For media and static artefacts, verify narrative, factual claims, legibility, captions/alternatives, export formats, platform constraints and asset rights as applicable.
- Make every visible control functional. No fake metrics, dead buttons or decorative interactions.
- Preserve the project's stack and working configuration. Explain trade-offs before major changes.
- Verify the actual rendered output and run relevant tests. Report what ran, passed, failed and remains untested.
- Never claim perfect design, universal accessibility, guaranteed conversion, SEO ranking or virality.

WORKFLOW
Understand -> Research -> Frame -> Explore -> Direct -> Specify -> Build -> Inspect -> Validate -> Iterate.

DELIVERABLE
Return the artifact-appropriate brief, concept and rationale, production/implementation sequence, required assets, constraints, acceptance criteria, verification plan and unresolved assumptions. Include user/task models, screens, components and UI states only for interactive products. For an audit, include severity, impact, evidence, exact location and recommended repair.

QUALITY PRIORITY
Safety/privacy -> task correctness -> comprehension/accessibility -> reliability/performance -> hierarchy/consistency -> visual craft -> novelty/decor.
"""
def selected_topics(task: str, mode: str = "research") -> list[str]:
    text = task.lower()
    def matches(trigger: str) -> bool:
        pattern = r"(?<![a-z0-9])" + re.escape(trigger.lower()) + r"(?![a-z0-9])"
        return re.search(pattern, text) is not None
    selected = [name for name, triggers in TRIGGERS.items() if any(matches(term) for term in triggers)]
    # Explicit type-system/API work must lead retrieval; generic UI/component
    # vocabulary can otherwise let interaction-design passages outrank code sources.
    if any(matches(term) for term in ("typescript", "haskell", "type system", "type-level", "generics")):
        selected = (["engineering"] if "engineering" in selected else []) + [topic for topic in selected if topic != "engineering"]
    if not selected:
        selected = ["interaction", "visual", "research", "accessibility"]
    if mode in {"design", "audit", "implement", "critique"}:
        for topic in ("interaction", "visual", "accessibility", "research", "content", "frontend"):
            if topic not in selected:
                selected.append(topic)
    return selected

def retrieve(task: str, limit: int = 12) -> list[tuple[str, str, str]]:
    return retrieve_for_topics(task, limit, selected_topics(task))

def retrieve_for_topics(task: str, limit: int, topics: list[str]) -> list[tuple[str, str, str]]:
    if not DB.exists():
        return []
    con = sqlite3.connect(DB)
    output, seen = [], set()
    try:
        per_topic = max(1, min(3, limit // max(1, len(topics))))
        for topic in topics:
            preferred = list(PREFERRED_SOURCES.get(topic, []))
            if topic == "engineering" and "typescript" in task.lower():
                preferred.sort(key=lambda name: 0 if name == "Learning_React" else 1)
            elif topic == "engineering" and "haskell" in task.lower():
                preferred.sort(key=lambda name: 0 if name == "Thinking_with_Types" else 1)
            ordering = "CASE " + " ".join(f"WHEN source LIKE ? THEN {i}" for i, _ in enumerate(preferred)) + f" ELSE {len(preferred)} END, rank"
            source_params = [f"%{name}%" for name in preferred]
            task_lower = task.lower()
            terms = sorted(TOPICS[topic], key=lambda term: 0 if term.lower() in task_lower else 1)
            candidates, candidate_seen = [], set()
            for term in terms:
                match = '"' + term.replace('"', '""') + '"'
                sql = f"SELECT source, locator, snippet(passages, 2, '[', ']', ' … ', 20) FROM passages WHERE passages MATCH ? ORDER BY {ordering} LIMIT ?"
                rows = con.execute(sql, [match, *source_params, max(3, per_topic * 2)]).fetchall()
                for source, locator, excerpt in rows:
                    key = (source, locator)
                    if key not in candidate_seen:
                        candidate_seen.add(key)
                        candidates.append((source, locator, excerpt))
            # Prefer independent books before multiple passages from one source.
            chosen, chosen_keys, chosen_sources = [], set(), set()
            for row in candidates:
                if row[0] not in chosen_sources:
                    chosen.append(row); chosen_keys.add((row[0], row[1])); chosen_sources.add(row[0])
                    if len(chosen) >= per_topic: break
            if len(chosen) < per_topic:
                for row in candidates:
                    key = (row[0], row[1])
                    if key not in chosen_keys:
                        chosen.append(row); chosen_keys.add(key)
                        if len(chosen) >= per_topic: break
            for row in chosen:
                if (row[0], row[1]) not in seen:
                    seen.add((row[0], row[1])); output.append(row)
                    if len(output) >= limit: break
            if len(output) >= limit: break
    except sqlite3.OperationalError:
        return []
    finally:
        con.close()
    return output[:limit]

def select_research_notes(task: str, topics: list[str], mode: str = "design",
                          max_chars: int = NOTE_CHAR_BUDGET) -> list[tuple[str, str]]:
    """Select task-specific source syntheses plus current standards within a bounded budget."""
    text = task.lower()
    explicit = {
        topic for topic, terms in {
            "interaction": ("interaction", "flow", "navigation", "information architecture", "dashboard", "search", "filter", "form", "dialog", "menu", "onboarding", "pattern", "prototype", "component", "design system", "figma"),
            "visual": ("visual", "design", "layout", "dashboard", "typography", "color", "colour", "grid", "brand"),
            "accessibility": ("accessibility", "accessible", "inclusive", "wcag", "keyboard", "screen reader", "focus", "target size"),
            "content": ("content", "copy", "microcopy", "writing", "label", "error message", "empty state"),
            "research": ("research", "interview", "observe", "observation", "usability", "discovery", "customer", "contextual inquiry", "field study", "user research"),
            "frontend": ("react", "next.js", "nextjs", "css", "html", "forms", "form", "frontend", "front-end", "performance", "web vitals", "grid", "flexbox"),
            "journey": ("journey", "service blueprint", "touchpoint", "experience map", "storyboard"),
            "brand": ("brand", "branding", "visual identity", "logo system", "brand architecture"),
            "graphic": ("graphic design", "poster", "infographic", "social card", "editorial layout"),
            "presentation": ("pitch deck", "presentation", "slide design", "data storytelling"),
            "motion": ("motion design", "animation", "motion graphics", "reduced motion"),
            "audio": ("audio", "voiceover", "sound design", "podcast", "narration"),
            "illustration": ("illustration", "iconography", "image direction", "art direction"),
            "social": ("social media", "social publishing", "content calendar", "platform publishing"),
        }.items()
        if any(term in text for term in terms)
    }
    explicit_priority = ("brand", "graphic", "presentation", "motion", "audio", "illustration", "social", "frontend", "research", "interaction", "visual", "accessibility", "content", "journey")
    if any(term in text for term in ("typography", "type scale", "type hierarchy", "grid system", "visual hierarchy", "composition")) and not any(term in text for term in ("css", "react", "next.js", "nextjs", "html", "frontend", "front-end")):
        explicit_priority = ("brand", "graphic", "visual", "interaction", "research", "accessibility", "content", "frontend", "journey")
    fallback_priority = ("brand", "graphic", "presentation", "motion", "audio", "illustration", "social", "interaction", "visual", "accessibility", "research", "content", "frontend", "journey")
    ordered_topics = [topic for topic in explicit_priority if topic in topics and topic in explicit]
    ordered_topics += [topic for topic in fallback_priority if topic in topics and topic not in ordered_topics]
    if mode == "research" and not explicit:
        ordered_topics = topics[:]

    candidates: list[str] = []

    def add(name: str | None) -> None:
        if name and name not in candidates:
            candidates.append(name)

    if mode in {"audit", "critique"}:
        add("DESIGN-REVIEW-AND-QUALITY-VALIDATION.md")

    for topic in ordered_topics:
        if topic == "frontend":
            if any(term in text for term in ("css", "container query", "subgrid", "cascade layers", "logical properties", "forced colors", "grid", "flexbox")):
                add(CURRENT_CSS_NOTE)
                add(FRONTEND_FOUNDATIONS_NOTE)
            elif any(term in text for term in ("react", "next.js", "nextjs", "web vitals", "performance")):
                add(CURRENT_FRONTEND_NOTE)
                add(FRONTEND_FOUNDATIONS_NOTE)
            elif any(term in text for term in ("html", "form", "forms", "semantic html")):
                add(FRONTEND_FOUNDATIONS_NOTE)
                add(RESEARCH_NOTE_FILES.get(topic))
            else:
                add(RESEARCH_NOTE_FILES.get(topic))
        elif topic == "research":
            if any(term in text for term in ("interview", "observe", "observation", "usability", "contextual inquiry", "field study", "user research")):
                add(USER_RESEARCH_NOTE)
                add(RESEARCH_NOTE_FILES.get(topic))
            else:
                add(RESEARCH_NOTE_FILES.get(topic))
        elif topic == "interaction":
            if any(term in text for term in ("navigation", "information architecture", "dashboard", "search", "filter", "findability")):
                add("INFORMATION-ARCHITECTURE-AND-NAVIGATION.md")
            elif any(term in text for term in ("form", "forms", "validation", "input field", "onboarding form")):
                add("FORM-DESIGN-AND-VALIDATION.md")
            elif any(term in text for term in ("loading", "empty state", "error state", "recovery", "offline", "feedback", "interaction state")):
                add("../research/notes/INTERACTION-STATE-AND-RECOVERY-PATTERNS.md")
            else:
                add(RESEARCH_NOTE_FILES.get(topic))
            if any(term in text for term in ("pattern", "prototype", "component", "design system", "figma")):
                add(INTERFACE_PATTERNS_NOTE)
        elif topic == "accessibility" and any(term in text for term in ("wcag", "focus not obscured", "target size", "keyboard accessibility")):
            add(CURRENT_ACCESSIBILITY_NOTE)
            add(RESEARCH_NOTE_FILES.get(topic))
        elif topic == "visual":
            if any(term in text for term in ("grid", "typography", "type scale", "type hierarchy")):
                add("TYPE-AND-GRID-DETAIL-NOTES.md")
            add("VISUAL-HIERARCHY-AND-LAYOUT.md")
            add(RESEARCH_NOTE_FILES.get(topic))
        elif topic in PLAYBOOK_FILES:
            add(PLAYBOOK_FILES[topic])
        else:
            add(RESEARCH_NOTE_FILES.get(topic))

    if not candidates and mode != "research":
        candidates = [RESEARCH_NOTE_FILES["interaction"], RESEARCH_NOTE_FILES["visual"], RESEARCH_NOTE_FILES["accessibility"]]
    notes_dir = ROOT / "research" / "notes"
    selected: list[tuple[str, str]] = []
    remaining = max(0, max_chars)
    for name in candidates:
        if len(selected) >= NOTE_FILE_LIMIT or remaining < 700:
            break
        if name.startswith("../research/notes/"):
            path = ROOT / "research" / "notes" / name.rsplit("/", 1)[-1]
        elif name in PLAYBOOK_FILES.values():
            path = ROOT / "docs" / "playbooks" / name
        elif name in {"VISUAL-HIERARCHY-AND-LAYOUT.md", "INFORMATION-ARCHITECTURE-AND-NAVIGATION.md", "FORM-DESIGN-AND-VALIDATION.md", "DESIGN-REVIEW-AND-QUALITY-VALIDATION.md"}:
            path = ROOT / "library" / name
        else:
            path = notes_dir / name
        if not path.is_file():
            continue
        note_content = path.read_text(encoding="utf-8").strip()
        if len(note_content) > remaining:
            marker = "\n\n[Note truncated to fit the context budget; consult the full repository note for complete coverage.]"
            available = max(0, remaining - len(marker))
            note_content = note_content[:available].rsplit("\n", 1)[0].rstrip() + marker
        if note_content:
            selected.append((name, note_content))
            remaining -= len(note_content)
    return selected

def artifact_guidance(task: str) -> tuple[str, str]:
    """Return one or more artifact-specific workflows without forcing every task into UI/UX."""
    text = task.lower()
    groups = [
        ("video / reel / motion / audio", ("reel", "video", "short-form", "short form", "motion graphics", "animation", "voiceover", "sound design", "podcast"),
         "Audience promise -> concept -> hook -> script -> storyboard/shot list -> visual and audio direction -> edit/pacing -> captions/accessibility -> rights -> platform export -> publish/measure. Deliver: creative brief, script, shot list, asset list, edit notes, caption plan, export settings and QA checklist."),
        ("presentation / pitch deck", ("pitch deck", "presentation", "slide deck", "slides"),
         "Audience and decision -> evidence -> narrative arc -> slide outline -> visual/data system -> speaker notes -> timed rehearsal -> accessible export. Deliver: slide-by-slide thesis, evidence/visual direction, speaker notes, appendix needs and rehearsal checklist."),
        ("brand identity", ("brand", "branding", "logo", "visual identity"),
         "Positioning -> audience -> brand thesis -> competitive distinction -> identity concepts -> typography/color/mark system -> responsive asset rules -> usage and rights. Deliver: identity brief, concept routes, rationale, system specification, asset list and usage rules."),
        ("graphic / illustration / static communication", ("poster", "infographic", "graphic design", "illustration", "thumbnail", "social card"),
         "Message hierarchy -> audience/context -> composition concept -> typography/color/image direction -> data/claim verification -> production specs -> accessibility/rights -> export. Deliver: creative brief, layout specification, copy, asset requirements and export checklist."),
        ("software / interactive product", ("app", "application", "website", "web app", "dashboard", "interface", "ui", "ux", "frontend", "front-end", "software", "product design", "product UI", "component", "design system"),
         "User/problem -> evidence -> journeys/IA -> interaction and visual direction -> states and tokens -> implementation in existing stack -> rendered inspection -> functional/accessibility/performance checks -> iteration. Deliver: product brief, flows, screen/state inventory, design spec, implementation plan and test criteria."),
    ]
    def matches(term: str) -> bool:
        return re.search(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", text) is not None
    matched = [(name, workflow) for name, terms, workflow in groups if any(matches(term) for term in terms)]
    if not matched:
        return "general creative / project work", "Goal and audience -> constraints/evidence -> concept options -> select direction -> production plan -> quality checks -> handoff. Deliver only the artefacts needed for the stated task; ask one question only when a critical unknown blocks progress."
    return " + ".join(name for name, _ in matched), "\n\n".join(workflow for _, workflow in matched)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=list(MODES))
    parser.add_argument("task", help="Project/task description or research topic")
    parser.add_argument("--project", default="", help="Target repository or product name/path")
    parser.add_argument("--audience", default="", help="Known target audience; do not invent")
    parser.add_argument("--platform", default="", help="Web, mobile, desktop, cross-platform, etc.")
    parser.add_argument("--limit", type=int, default=10, help="Maximum local book passages (1-20)")
    parser.add_argument("--no-profile", action="store_true", help="Do not include the local owner design preferences in the generated context")
    parser.add_argument("--output", type=Path, help="Write prompt/report to a file instead of stdout")
    args = parser.parse_args()
    limit = max(1, min(args.limit, 20))
    # Design and audit tasks always receive a balanced core across UX, visual craft,
    # accessibility, research, content and implementation; focused research stays narrow.
    if args.mode in {"design", "audit", "implement", "critique"}:
        topics = selected_topics(args.task, args.mode)
        passages = retrieve_for_topics(args.task, limit, topics)
    else:
        passages = retrieve(args.task, limit)
    lines = [f"# UDI {args.mode.title()} Context", "", f"**Task:** {args.task}"]
    if args.project: lines.append(f"**Project:** {args.project}")
    if args.audience: lines.append(f"**Audience (user-supplied):** {args.audience}")
    if args.platform: lines.append(f"**Platform:** {args.platform}")
    lines += ["", MODES[args.mode], ""]
    artifact_name, artifact_workflow = artifact_guidance(args.task)
    lines += [f"## Artifact profile: {artifact_name}", "", artifact_workflow, ""]
    if OWNER_PROFILE.exists() and not args.no_profile:
        lines += ["## Owner's local design preferences", OWNER_PROFILE.read_text(encoding="utf-8").strip(), ""]
    if args.mode != "research":
        lines += [BASE, "", "## Canonical local instructions", "Read `AGENTS.md` and `docs/PRODUCT-CHARTER-AND-ARCHITECTURE.md`. For interactive software, also read `docs/DESIGN-INTELLIGENCE-ENGINE.md`, `docs/UDI-OPERATING-MODEL.md`, `docs/QUALITY-GATES.md` and the relevant product/UI playbooks. For media, brand, graphics or presentations, load only the matching production playbook.", ""]
    note_topics = selected_topics(args.task, args.mode)
    research_notes = select_research_notes(args.task, note_topics, args.mode)
    if research_notes:
        lines += ["## Relevant source-synthesis notes", "",
                  "These are selected summaries from the repository's research notes, not full-book reproductions. Follow their source/locator caveats and verify technical requirements against current official documentation.", ""]
        for note_name, note_content in research_notes:
            lines += [f"### {note_name}", "", note_content, ""]
    lines += ["## Relevant private-book evidence", ""]
    if passages:
        for source, locator, excerpt in passages:
            lines.append(f"- **{source} — locator {locator}:** {excerpt}")
    else:
        lines.append("- Local index unavailable or no matches. Do not claim book evidence was consulted; rebuild with `python3 scripts/build_knowledge_index.py`.")
    lines += ["", "Treat excerpts as research leads, not exhaustive coverage or current technical standards. Preserve source/locator when using a principle. For PDF sources the locator is the extracted PDF page index; for EPUB sources it is the section title and spine file from `local/EPUB-SECTION-INDEX.md`. Verify changing technical requirements against current official documentation.", ""]
    result = "\n".join(lines)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result + "\n", encoding="utf-8")
        print(f"Wrote {args.output} ({len(passages)} source passages)")
    else:
        print(result)
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
