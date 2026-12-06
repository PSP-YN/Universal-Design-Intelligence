import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "udi_design.py"
spec = importlib.util.spec_from_file_location("udi_design", SCRIPT)
udi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(udi)


class UdiDesignTests(unittest.TestCase):
    def test_modes_are_complete_and_artifact_neutral(self):
        self.assertTrue({"design", "audit", "implement", "critique", "research"}.issubset(udi.MODES))
        self.assertIn("artifact", udi.MODES["audit"])
        self.assertIn("requested artifact", udi.MODES["critique"])

    def test_topic_routing(self):
        self.assertIn("accessibility", udi.selected_topics("accessible mobile app UI"))
        self.assertIn("frontend", udi.selected_topics("responsive React web app"))
        self.assertIn("behavior", udi.selected_topics("ethical choice architecture"))
        self.assertIn("engineering", udi.selected_topics("TypeScript component API"))
        self.assertEqual(udi.selected_topics("TypeScript component API")[0], "engineering")
        self.assertEqual(udi.selected_topics("Haskell type system and generics")[0], "engineering")
        self.assertIn("architecture", udi.selected_topics("data model reliability"))
        self.assertEqual(udi.selected_topics("journey mapping"), ["journey"])
        self.assertTrue({"interaction", "visual", "accessibility", "research", "content", "frontend"}.issubset(udi.selected_topics("build a developer tool", "design")))
        self.assertEqual(udi.selected_topics("journey mapping", "research"), ["journey"])

    def test_retrieval_is_bounded_and_structured(self):
        rows = udi.retrieve("typography hierarchy", 3)
        self.assertLessEqual(len(rows), 3)
        self.assertTrue(all(len(row) == 3 for row in rows))
        visual_sources = [row[0] for row in udi.retrieve("typography hierarchy", 12)]
        self.assertFalse(any("Thinking_with_Types_Type_level" in source for source in visual_sources))

    def test_design_context_selects_relevant_research_notes_within_budget(self):
        topics = udi.selected_topics("design a SaaS dashboard", "design")
        notes = udi.select_research_notes("design a SaaS dashboard", topics, "design")
        names = [name for name, _ in notes]
        self.assertIn("INFORMATION-ARCHITECTURE-AND-NAVIGATION.md", names)
        self.assertIn("VISUAL-HIERARCHY-AND-LAYOUT.md", names)
        self.assertLessEqual(len(notes), udi.NOTE_FILE_LIMIT)
        self.assertLessEqual(sum(len(content) for _, content in notes), udi.NOTE_CHAR_BUDGET)

    def test_visual_design_includes_library_hierarchy_guide(self):
        topics = udi.selected_topics("visual design and layout hierarchy", "design")
        notes = udi.select_research_notes("visual design and layout hierarchy", topics, "design")
        self.assertIn("VISUAL-HIERARCHY-AND-LAYOUT.md", [name for name, _ in notes])

    def test_dashboard_navigation_includes_information_architecture_guide(self):
        topics = udi.selected_topics("design a dashboard with navigation and search", "design")
        notes = udi.select_research_notes("design a dashboard with navigation and search", topics, "design")
        self.assertIn("INFORMATION-ARCHITECTURE-AND-NAVIGATION.md", [name for name, _ in notes])

    def test_forms_include_form_design_guide(self):
        topics = udi.selected_topics("design accessible forms with validation", "design")
        notes = udi.select_research_notes("design accessible forms with validation", topics, "design")
        self.assertIn("FORM-DESIGN-AND-VALIDATION.md", [name for name, _ in notes])

    def test_audit_includes_design_review_playbook(self):
        topics = udi.selected_topics("audit the visual design and responsive layout", "audit")
        notes = udi.select_research_notes("audit the visual design and responsive layout", topics, "audit")
        self.assertIn("DESIGN-REVIEW-AND-QUALITY-VALIDATION.md", [name for name, _ in notes])

    def test_prompt_contract_defines_project_intelligence_workbench(self):
        self.assertIn("project intelligence workbench", udi.BASE.lower())
        self.assertIn("not a saas product", udi.BASE.lower())

    def test_artifact_guidance_is_specific_and_does_not_force_ui_into_media(self):
        name, workflow = udi.artifact_guidance("Create a short-form video reel for a student startup")
        self.assertEqual(name, "video / reel / motion / audio")
        self.assertIn("storyboard", workflow)
        self.assertNotIn("screen/state inventory", workflow)
        name, workflow = udi.artifact_guidance("Design a React dashboard")
        self.assertEqual(name, "software / interactive product")
        self.assertIn("rendered inspection", workflow)

    def test_presentation_and_brand_get_distinct_workflows(self):
        self.assertEqual(udi.artifact_guidance("Create a pitch deck")[0], "presentation / pitch deck")
        self.assertEqual(udi.artifact_guidance("Build a brand identity system")[0], "brand identity")
        combined, workflow = udi.artifact_guidance("Create a short-form video reel and pitch deck")
        self.assertIn("video / reel", combined)
        self.assertIn("presentation / pitch deck", combined)
        self.assertIn("speaker notes", workflow)

    def test_css_tasks_select_current_css_standards(self):
        topics = udi.selected_topics("CSS container queries and logical properties", "design")
        notes = udi.select_research_notes("CSS container queries and logical properties", topics, "design")
        self.assertIn(udi.CURRENT_CSS_NOTE, [name for name, _ in notes])

    def test_typography_and_grid_tasks_select_type_grid_notes(self):
        topics = udi.selected_topics("responsive typography and grid system", "design")
        notes = udi.select_research_notes("responsive typography and grid system", topics, "design")
        self.assertIn("TYPE-AND-GRID-DETAIL-NOTES.md", [name for name, _ in notes])

    def test_research_note_budget_marks_truncated_content(self):
        topics = udi.selected_topics("visual design", "design")
        notes = udi.select_research_notes("visual design", topics, "design", max_chars=1400)
        self.assertTrue(notes)
        self.assertLessEqual(sum(len(content) for _, content in notes), 1400)
        self.assertIn("truncated to fit the context budget", notes[0][1])

    def test_explicit_accessibility_research_includes_wcag_addendum(self):
        topics = udi.selected_topics("WCAG 2.2 keyboard focus and target size audit", "audit")
        notes = udi.select_research_notes("WCAG 2.2 keyboard focus and target size audit", topics, "audit")
        names = [name for name, _ in notes]
        self.assertIn(udi.CURRENT_ACCESSIBILITY_NOTE, names)

    def test_react_work_includes_current_framework_crosscheck(self):
        topics = udi.selected_topics("React dashboard component architecture", "design")
        notes = udi.select_research_notes("React dashboard component architecture", topics, "design")
        names = [name for name, _ in notes]
        self.assertIn(udi.CURRENT_FRONTEND_NOTE, names)
        self.assertIn(udi.FRONTEND_FOUNDATIONS_NOTE, names)

    def test_user_research_tasks_select_observation_chapter_notes(self):
        topics = udi.selected_topics("contextual inquiry and usability testing", "research")
        notes = udi.select_research_notes("contextual inquiry and usability testing", topics, "research")
        names = [name for name, _ in notes]
        self.assertIn(udi.USER_RESEARCH_NOTE, names)

    def test_pattern_and_prototype_tasks_select_interface_pattern_notes(self):
        topics = udi.selected_topics("prototype a reusable interface pattern library", "design")
        notes = udi.select_research_notes("prototype a reusable interface pattern library", topics, "design")
        names = [name for name, _ in notes]
        self.assertIn(udi.INTERFACE_PATTERNS_NOTE, names)

    def test_html_forms_select_frontend_foundations_notes(self):
        topics = udi.selected_topics("semantic HTML forms and native validation", "design")
        notes = udi.select_research_notes("semantic HTML forms and native validation", topics, "design")
        names = [name for name, _ in notes]
        self.assertIn(udi.FRONTEND_FOUNDATIONS_NOTE, names)

    def test_focused_research_selects_domain_note(self):
        topics = udi.selected_topics("journey mapping", "research")
        notes = udi.select_research_notes("journey mapping", topics, "research")
        self.assertEqual([name for name, _ in notes], ["RESEARCH-AND-CONTENT-CHAPTER-NOTES.md"])

    @unittest.skipUnless(udi.DB.exists(), "private local book index is not included in clean CI checkouts")
    def test_topic_retrieval_uses_domain_sources(self):
        cases = [
            ("typography and visual hierarchy", "Refactoring_UI"),
            ("accessibility and inclusive design", "A_Web_for_Everyone"),
            ("user interviews and observation", "Observing_the_user_experience"),
            ("React CSS responsive frontend", "CSS_The_Definitive_Guide"),
            ("ethical choice architecture", "Nudge"),
            ("Haskell type system and generics", "Thinking_with_Types"),
            ("TypeScript component API", "Learning_React"),
            ("data architecture and reliability", "Designing_Data_Intensive_Applications"),
        ]
        for query, expected in cases:
            with self.subTest(query=query):
                sources = [row[0] for row in udi.retrieve(query, 12)]
                self.assertTrue(any(expected in source for source in sources), f"{expected} missing for {query}: {sources}")
                if query.startswith("TypeScript"):
                    self.assertIn("Learning_React", sources[0])
                if query.startswith("Haskell"):
                    self.assertIn("Thinking_with_Types", sources[0])

    def test_creative_playbooks_are_routed(self):
        cases = [
            ("design a brand identity system and logo rules", "brand", "BRAND-IDENTITY-SYSTEMS.md"),
            ("create a graphic design poster and infographic", "graphic", "GRAPHIC-DESIGN-AND-STATIC-ASSETS.md"),
            ("build a startup pitch deck presentation", "presentation", "PRESENTATION-AND-PITCH-DECK-DESIGN.md"),
            ("create motion design and animation", "motion", "MOTION-DESIGN-AND-ANIMATION.md"),
            ("produce a voiceover and audio sound design", "audio", "AUDIO-VOICE-AND-SOUND-DESIGN.md"),
            ("create illustration and iconography direction", "illustration", "ILLUSTRATION-ICONOGRAPHY-AND-IMAGE-DIRECTION.md"),
            ("plan social publishing and measurement", "social", "SOCIAL-PUBLISHING-AND-MEASUREMENT.md"),
        ]
        for task, topic, expected_note in cases:
            with self.subTest(task=task):
                topics = udi.selected_topics(task, "design")
                self.assertIn(topic, topics)
                notes = udi.select_research_notes(task, topics, "design")
                self.assertIn(expected_note, [name for name, _ in notes])


if __name__ == "__main__":
    unittest.main()
