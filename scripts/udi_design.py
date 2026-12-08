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
    "accessibility": ["inclusive design", "accessibility", "disability", "keyboard", "contrast", "cognitive accessibility", "captions", "subtitles", "audio description", "transcript"],
    "content": ["content design", "microcopy", "voice", "UX writing", "error message", "empty state", "labels", "instructions", "plain language"],
    "behavior": ["choice architecture", "nudge", "behavior", "decision", "ethics", "motivation"],
    "frontend": ["responsive design", "CSS layout", "React", "CSS", "web performance", "interface", "mobile-first"],
    "journey": ["journey mapping", "experience mapping", "service blueprint", "storyboard", "touchpoint"],
    "architecture": ["data model", "reliability", "consistency", "replication", "failure handling", "schema", "filesystem", "file system", "atomicity", "atomic", "concurrency", "race condition", "symlink", "path containment", "path traversal", "file overwrite", "file creation", "permissions", "security policy", "revocation", "transaction"],
    "engineering": ["types", "type system", "generics", "dependent types", "type families", "TypeScript", "component API"],
    "brand": ["brand identity", "visual identity", "logo system", "brand architecture", "positioning"],
    "graphic": ["graphic design", "poster", "infographic", "social card", "editorial layout"],
    "presentation": ["pitch deck", "presentation design", "slide design", "data storytelling", "speaker notes"],
    "motion": ["motion design", "animation", "reduced motion", "motion graphics", "transition", "video", "storyboard", "pacing"],
    "audio": ["audio production", "voiceover", "sound design", "mixing", "audio accessibility", "narration", "captions", "subtitles", "transcript", "captioning"],
    "illustration": ["illustration", "iconography", "image direction", "image licensing", "alt text"],
    "social": ["social publishing", "social media strategy", "content calendar", "platform publishing", "engagement measurement"],
}
TRIGGERS = {
    "research": ("research", "interview", "observe", "observation", "usability", "test users", "persona", "validate", "discovery", "contextual inquiry", "field study", "user research"),
    "interaction": ("interaction", "flow", "navigation", "form", "dialog", "menu", "feedback", "onboarding", "dashboard", "app", "interface", "ui", "ux", "pattern", "patterns", "prototype", "prototyping", "component", "components", "design system", "figma", "status", "review status", "workflow"),
    "visual": ("visual", "design", "layout", "dashboard", "typography", "color", "colour", "grid", "brand", "landing page", "ui", "interface"),
    "accessibility": ("accessibility", "accessible", "inclusive", "wcag", "keyboard", "screen reader", "contrast", "disability", "captions", "subtitles", "audio description", "transcript"),
    "content": ("content", "copy", "microcopy", "writing", "label", "labels", "instructions", "understand", "explain", "error message", "empty state", "onboarding", "form"),
    "behavior": ("behavior", "behaviour", "nudge", "motivation", "conversion", "choice architecture", "choice design"),
    "frontend": ("web", "mobile", "responsive", "react", "css", "html", "forms", "form", "frontend", "front-end", "web performance", "web vitals", "dashboard", "app", "interface", "grid", "flexbox"),
    "journey": ("journey", "service blueprint", "touchpoint", "experience map", "storyboard", "user flow"),
    "architecture": ("architecture", "data model", "database", "reliability", "consistency", "offline", "latency", "replication", "filesystem", "file system", "atomicity", "atomic", "concurrency", "race condition", "symlink", "path containment", "path traversal", "file overwrite", "file creation", "permissions", "security policy", "revocation", "transaction", "destructive action", "write_file"),
    "engineering": ("typescript", "haskell", "type system", "type-level", "types", "generics", "component api", "component library", "design tokens", "react component"),
    "brand": ("brand", "branding", "visual identity", "logo system", "brand architecture", "brand guidelines"),
    "graphic": ("graphic design", "poster", "infographic", "social card", "editorial layout", "thumbnail design"),
    "presentation": ("pitch deck", "presentation", "slide design", "data storytelling", "speaker notes"),
    "motion": ("motion design", "animation", "motion graphics", "reduced motion", "animated transition", "video", "storyboard", "screen recording", "pacing"),
    "audio": ("audio", "voiceover", "voice over", "sound design", "podcast", "audio mixing", "narration", "captions", "caption", "subtitles", "transcript"),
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
    "architecture": ["Designing_Data_Intensive_Applications"],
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
    media_task = any(matches(term) for term in ("video", "reel", "voiceover", "voice over", "narration", "podcast", "motion graphics", "storyboard"))
    system_task = any(matches(term) for term in ("filesystem", "file system", "atomicity", "atomic", "concurrency", "race condition", "symlink", "path containment", "path traversal", "file overwrite", "file creation", "permissions", "security policy", "revocation", "transaction", "destructive action", "write_file"))
    if system_task and not media_task:
        selected = ["architecture"]
    if media_task:
        media_topics = {"motion", "audio", "accessibility", "visual", "presentation", "illustration", "graphic"}
        selected = [topic for topic in selected if topic in media_topics]
        for topic in ("motion", "audio"):
            if topic not in selected:
                selected.append(topic)
    if mode == "design" and not system_task and not media_task:
        for topic in ("interaction", "visual", "accessibility", "research", "content", "frontend"):
            if topic not in selected:
                selected.append(topic)
    return selected

def retrieve(task: str, limit: int = 12) -> list[tuple[str, str, str]]:
    return retrieve_for_topics(task, limit, selected_topics(task))

def _looks_like_backmatter_index(content: str) -> bool:
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if len(lines) < 8:
        return False
    entries = sum(1 for line in lines if re.search(r",\s*\d{1,4}(?:[–-]\d{1,4})?\s*$", line)
                  or re.search(r"\bSee also\b", line, re.IGNORECASE))
    return entries >= 5 and entries / len(lines) >= 0.30


def _looks_like_contents_page(content: str) -> bool:
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if len(lines) < 8:
        return False
    numbered = sum(bool(re.search(r"\s\d{1,4}$", line)) for line in lines)
    return numbered >= 8 and numbered / len(lines) >= 0.45


def _task_matched_retrieval_terms(task: str, topic: str) -> list[str]:
    """Return only concepts explicitly present in the task or justified by a narrow alias."""
    text = task.lower()
    aliases = {
        "interaction": {
            "status": ["status", "feedback"], "state": ["feedback"],
            "review status": ["status", "feedback"],
            "error": ["constraint"], "mistake": ["constraint"],
        },
        "accessibility": {
            "accessible": ["inclusive design"], "inclusive": ["inclusive design"],
            "captions": ["captions"], "subtitles": ["subtitles"], "audio description": ["audio description"],
            "transcript": ["transcript"],
            "screen reader": ["keyboard", "accessibility"],
            "assistive technology": ["keyboard", "accessibility"],
            "keyboard": ["keyboard"], "contrast": ["contrast"],
            "disability": ["disability"],
        },
        "content": {
            "understand": ["labels", "instructions"], "explain": ["labels", "instructions"],
            "label": ["labels"], "field label": ["labels"], "help text": ["instructions"],
            "instruction": ["instructions"], "copy": ["UX writing"], "microcopy": ["microcopy"],
        },
        "visual": {"visual hierarchy": ["hierarchy"], "layout": ["composition"]},
        "research": {"user": ["interview", "observation"]},
        "frontend": {"web app": ["interface"], "react": ["React"], "responsive": ["responsive design"]},
        "audio": {"narration": ["narration"], "voiceover": ["voiceover"], "captions": ["captions"], "subtitles": ["subtitles"], "transcript": ["transcript"]},
        "motion": {"storyboard": ["storyboard"], "animation": ["animation"]},
    }

    def present(term: str) -> bool:
        return re.search(r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])", text) is not None

    selected = [term for term in TOPICS.get(topic, []) if present(term)]
    if topic == "motion":
        selected = [term for term in selected if term not in {"video", "pacing"}]
    if topic == "accessibility" and not any(present(term) for term in (
        "keyboard", "screen reader", "assistive technology", "contrast", "inclusive design", "disability"
    )):
        selected = [term for term in selected if term not in {"accessibility", "cognitive accessibility"}]
    for trigger, expansions in aliases.get(topic, {}).items():
        if present(trigger):
            selected.extend(expansions)
    # Stable de-duplication preserves the authored concept order.
    return list(dict.fromkeys(selected))


def retrieve_for_topics(task: str, limit: int, topics: list[str], strict: bool = False) -> list[tuple[str, str, str]]:
    """Retrieve source-located passages; strict mode never searches unrelated topic defaults."""
    if not DB.exists() or limit <= 0:
        return []
    con = sqlite3.connect(DB)
    output, seen = [], set()
    try:
        per_topic = 1 if strict else max(1, min(3, limit // max(1, len(topics))))
        task_lower = task.lower()
        for topic in topics:
            preferred = list(PREFERRED_SOURCES.get(topic, []))
            if topic == "engineering" and "typescript" in task_lower:
                preferred.sort(key=lambda name: 0 if name == "Learning_React" else 1)
            elif topic == "engineering" and "haskell" in task_lower:
                preferred.sort(key=lambda name: 0 if name == "Thinking_with_Types" else 1)
            terms = _task_matched_retrieval_terms(task, topic) if strict else list(TOPICS[topic])
            if not terms:
                continue
            candidates: dict[tuple[str, str], tuple[float, int, str, str, str]] = {}

            def collect(search_queries: list[str]) -> None:
                for match in search_queries:
                    source_guard = " AND source LIKE ?" if topic == "architecture" else ""
                    params = [match]
                    if topic == "architecture":
                        params.append("%Designing_Data_Intensive_Applications%")
                    sql = f"SELECT source, locator, snippet(passages, 2, '[', ']', ' … ', 20), bm25(passages), content FROM passages WHERE passages MATCH ?{source_guard} ORDER BY rank LIMIT ?"
                    for source, locator, excerpt, score, content in con.execute(sql, [*params, 120]).fetchall():
                        if _looks_like_backmatter_index(content) or _looks_like_contents_page(content):
                            continue
                        if strict and "appendix" in content.lower() and not any(
                            term in task_lower for term in ("wcag", "success criterion", "standard", "regulation")
                        ):
                            continue
                        key = (source, locator)
                        coverage = sum(1 for concept in terms if re.search(
                            r"(?<![a-z0-9])" + re.escape(concept.lower()) + r"(?![a-z0-9])",
                            content.lower(),
                        ))
                        previous = candidates.get(key)
                        candidate = (float(score), coverage, source, locator, excerpt)
                        if previous is None or (-candidate[1], candidate[0]) < (-previous[1], previous[0]):
                            candidates[key] = candidate

            if strict and len(terms) > 1:
                combined = ' AND '.join('"' + term.replace('"', '""') + '"' for term in terms)
                collect([combined])
                # If no passage covers the full concept set, retrieve the individual
                # task-matched concepts and rank by passage-level concept coverage.
                if not candidates:
                    collect(['"' + term.replace('"', '""') + '"' for term in terms])
            else:
                collect(['"' + term.replace('"', '""') + '"' for term in terms])
            preferred_rank = {name: index for index, name in enumerate(preferred)}
            if strict:
                ranked = sorted(candidates.values(), key=lambda item: (
                    -item[1], item[0],
                    min((rank for name, rank in preferred_rank.items() if name in item[2]), default=len(preferred)),
                    item[2], item[3],
                ))
            else:
                ranked = sorted(candidates.values(), key=lambda item: (
                    min((rank for name, rank in preferred_rank.items() if name in item[2]), default=len(preferred)),
                    item[0], item[2], item[3],
                ))
            chosen, chosen_sources = [], set()
            for score, coverage, source, locator, excerpt in ranked:
                if source not in chosen_sources:
                    chosen.append((source, locator, excerpt)); chosen_sources.add(source)
                    if len(chosen) >= per_topic:
                        break
            if len(chosen) < per_topic:
                chosen_keys = {(source, locator) for source, locator, _ in chosen}
                for score, coverage, source, locator, excerpt in ranked:
                    if (source, locator) not in chosen_keys:
                        chosen.append((source, locator, excerpt)); chosen_keys.add((source, locator))
                        if len(chosen) >= per_topic:
                            break
            for row in chosen:
                key = (row[0], row[1])
                if key not in seen:
                    seen.add(key); output.append(row)
                    if len(output) >= limit:
                        return output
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
            "content": ("content", "copy", "microcopy", "writing", "label", "labels", "instructions", "understand", "explain", "error message", "empty state"),
            "research": ("research", "interview", "observe", "observation", "usability", "discovery", "customer", "contextual inquiry", "field study", "user research"),
            "frontend": ("react", "next.js", "nextjs", "css", "html", "forms", "form", "frontend", "front-end", "performance", "web vitals", "grid", "flexbox"),
            "architecture": ("filesystem", "file system", "atomicity", "atomic", "concurrency", "race condition", "symlink", "path containment", "path traversal", "file overwrite", "file creation", "permissions", "security policy", "revocation", "transaction", "destructive action", "write_file", "reliability", "consistency", "replication"),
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
    explicit_priority = ("architecture", "brand", "graphic", "presentation", "motion", "audio", "illustration", "social", "frontend", "research", "interaction", "visual", "accessibility", "content", "journey")
    if any(term in text for term in ("typography", "type scale", "type hierarchy", "grid system", "visual hierarchy", "composition")) and not any(term in text for term in ("css", "react", "next.js", "nextjs", "html", "frontend", "front-end")):
        explicit_priority = ("brand", "graphic", "visual", "interaction", "research", "accessibility", "content", "frontend", "journey")
    fallback_priority = ("architecture", "brand", "graphic", "presentation", "motion", "audio", "illustration", "social", "interaction", "visual", "accessibility", "research", "content", "frontend", "journey")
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
        elif topic == "architecture":
            add("DESIGNING-DATA-INTENSIVE-APPLICATIONS-CHAPTER-SYNTHESIS.md")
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
        ("software engineering / systems implementation", ("filesystem", "file system", "write_file", "backend", "api", "bug fix", "bug", "refactor", "security", "concurrency", "race condition", "symlink", "path containment", "path traversal", "atomic", "file overwrite", "file creation", "permissions", "security policy", "revocation", "transaction", "runtime", "protocol", "regression test", "unit test", "integration test"),
         "Task and invariants -> inspect existing code and policy boundaries -> identify threat, race and failure cases -> preserve compatibility -> implement the smallest safe change -> focused regression tests -> full relevant suite -> static/security checks -> review diff and report verified behavior. Deliver: implementation plan, invariants, threat/failure matrix, code changes, regression tests and verification record. Verify filesystem and platform semantics against current official documentation; do not infer guarantees from design principles."),
        ("software / interactive product", ("app", "application", "website", "web app", "dashboard", "interface", "ui", "ux", "frontend", "front-end", "software", "product design", "product UI", "component", "design system"),
         "User/problem -> evidence -> journeys/IA -> interaction and visual direction -> states and tokens -> implementation in existing stack -> rendered inspection -> functional/accessibility/performance checks -> iteration. Deliver: product brief, flows, screen/state inventory, design spec, implementation plan and test criteria."),
    ]
    def matches(term: str) -> bool:
        return re.search(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", text) is not None
    matched = [(name, workflow) for name, terms, workflow in groups if any(matches(term) for term in terms)]
    media_task = any(matches(term) for term in ("reel", "video", "short-form", "short form", "motion graphics", "animation", "voiceover", "sound design", "podcast"))
    code_intent = any(matches(term) for term in (
        "implement backend", "implement api", "fix bug", "fix code", "fix backend",
        "debug code", "debug backend", "refactor code", "harden backend", "harden security",
        "write code", "add regression test", "unit test", "integration test", "build backend",
        "develop api", "software implementation",
    ))
    if media_task and not code_intent:
        matched = [(name, workflow) for name, workflow in matched if name != "software engineering / systems implementation"]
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
        passages = retrieve_for_topics(args.task, limit, topics, strict=args.mode in {"audit", "critique", "implement"})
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
