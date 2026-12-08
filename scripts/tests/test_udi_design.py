import importlib.util
import json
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

    def test_official_decision_language_does_not_trigger_behavior_design_retrieval(self):
        topics = udi.selected_topics("Prevent preliminary screening from being read as an official government decision.", "audit")
        self.assertNotIn("behavior", topics)
        self.assertIn("interaction", topics)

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

    def test_audit_retrieval_is_strictly_limited_to_task_matched_concepts(self):
        task = "Audit supplier evidence review status, workflow and accessibility."
        topics = udi.selected_topics(task, "audit")
        self.assertIn("interaction", topics)
        self.assertIn("accessibility", topics)
        self.assertNotIn("visual", topics)
        self.assertNotIn("frontend", topics)
        self.assertEqual(udi._task_matched_retrieval_terms(task, "interaction"), ["status", "feedback"])
        self.assertEqual(udi._task_matched_retrieval_terms(task, "accessibility"), [])
        self.assertEqual(udi._task_matched_retrieval_terms(task, "visual"), [])
        self.assertEqual(udi._task_matched_retrieval_terms("Explain document type and missing issuer values.", "content"), ["labels", "instructions"])

    def test_strict_retrieval_suppresses_appendix_noise_when_task_is_not_standards_research(self):
        import sqlite3, tempfile
        from unittest.mock import patch
        with tempfile.NamedTemporaryFile(suffix=".sqlite3") as tmp:
            db = sqlite3.connect(tmp.name)
            db.execute("CREATE VIRTUAL TABLE passages USING fts5(source UNINDEXED, locator UNINDEXED, content)")
            db.executemany("INSERT INTO passages VALUES(?,?,?)", [
                ("A Web for Everyone", "202", "Labels prompts instructions and feedback help users understand tasks. Provide guidance at the right time."),
                ("A Web for Everyone", "253", "Appendix B WCAG 2.0 3.3.2 Labels or Instructions are provided when content requires user input."),
            ])
            db.commit(); db.close()
            with patch.object(udi, "DB", Path(tmp.name)):
                rows = udi.retrieve_for_topics("Explain document type and issuer labels and instructions.", 5, ["content"], strict=True)
        self.assertEqual([row[1] for row in rows], ["202"], rows)

    def test_strict_retrieval_does_not_fill_quota_with_unmatched_topic_defaults(self):
        import sqlite3, tempfile
        from unittest.mock import patch
        with tempfile.NamedTemporaryFile(suffix=".sqlite3") as tmp:
            db = sqlite3.connect(tmp.name)
            db.execute("CREATE VIRTUAL TABLE passages USING fts5(source UNINDEXED, locator UNINDEXED, content)")
            db.executemany("INSERT INTO passages VALUES(?,?,?)", [
                ("About Face", "388", "Rich modeless feedback communicates the status of an object or process."),
                ("Typography Book", "98", "Typography hierarchy and visual composition support clear reading."),
                ("Accessibility Book", "20", "Accessibility guidance supports inclusive access for people with disabilities."),
            ])
            db.commit(); db.close()
            with patch.object(udi, "DB", Path(tmp.name)):
                rows = udi.retrieve_for_topics(
                    "Audit supplier evidence review status, workflow and accessibility.", 12,
                    ["interaction", "visual", "accessibility"], strict=True,
                )
        self.assertTrue(any(row[0] == "About Face" for row in rows), rows)
        self.assertFalse(any(row[0] == "Accessibility Book" for row in rows), rows)
        self.assertFalse(any(row[0] == "Typography Book" for row in rows), rows)

    @unittest.skipUnless(udi.DB.exists(), "private local book index is not included in clean CI")
    def test_procureproof_applied_pilot_retrieval_gold_set(self):
        task = (
            "Audit the supplier evidence passport workflow in ProcureProof: help an Indian MSME procurement user "
            "understand document type, issuer, reference, expiry, review status and the difference between team "
            "review and independent issuer verification. Prevent false trust, ambiguous status, missed expiry and "
            "unsupported authenticity claims. Identify UX, accessibility, interaction states and verification "
            "boundaries from the actual existing implementation."
        )
        topics = udi.selected_topics(task, "audit")
        rows = udi.retrieve_for_topics(task, 12, topics, strict=True)
        actual = {(source, locator) for source, locator, _ in rows}
        expected = {
            ("About_Face_The_Essentials_of_Interact_z_library_sk,_1lib_sk,.pdf", "388"),
            ("Strategic Writing for UX Drive Engagement, Conversion, and Retention with Every Word (Torrey Podmajersky) (z-library.sk, 1lib.sk, z-lib.sk).pdf", "81"),
        }
        self.assertEqual(actual, expected, rows)

    @unittest.skipUnless(
        udi.DB.exists() and (Path(__file__).resolve().parents[2] / "benchmarks" / "applied_project_cases.json").exists(),
        "private local book index / applied-project gold set is not included in clean CI",
    )
    def test_additional_real_project_retrieval_gold_sets(self):
        cases_path = Path(__file__).resolve().parents[2] / "benchmarks" / "applied_project_cases.json"
        cases = json.loads(cases_path.read_text(encoding="utf-8"))["additional_cases"]
        self.assertGreaterEqual(len(cases), 2)
        for case in cases:
            with self.subTest(project=case["project"], task=case["task_id"]):
                topics = udi.selected_topics(case["task"], "audit")
                rows = udi.retrieve_for_topics(case["task"], 12, topics, strict=True)
                actual = {(source, locator) for source, locator, _ in rows}
                expected = {
                    (item["source_contains"], item["locator"])
                    for item in case["expected_retrieval"]
                }
                for source_fragment, locator in expected:
                    self.assertTrue(any(source_fragment in source and loc == locator for source, loc in actual), rows)
                self.assertEqual(len(actual), len(expected), rows)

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

    def test_systems_engineering_tasks_route_away_from_visual_design(self):
        task = "Harden JARVIS write_file: prevent symlink substitution, concurrent file clobbering and unsafe overwrite; require approval and add regression tests."
        name, workflow = udi.artifact_guidance(task)
        self.assertEqual(name, "software engineering / systems implementation")
        self.assertIn("threat, race and failure cases", workflow)
        topics = udi.selected_topics(task, "implement")
        self.assertIn("architecture", topics)
        self.assertNotIn("visual", topics)
        self.assertNotIn("interaction", topics)
        notes = udi.select_research_notes(task, topics, "implement")
        names = [name for name, _ in notes]
        self.assertIn("DESIGNING-DATA-INTENSIVE-APPLICATIONS-CHAPTER-SYNTHESIS.md", names)
        self.assertNotIn("OPERATIONAL-DESIGN-PRINCIPLES.md", names)
        self.assertNotIn("PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md", names)
        rows = udi.retrieve_for_topics(task, 12, topics)
        self.assertTrue(rows, "expected engineering evidence from the local library")
        self.assertTrue(all("Designing_Data_Intensive_Applications" in row[0] for row in rows), rows)

    def test_media_retrieval_prioritizes_caption_and_narration_evidence_not_generic_ui_labels(self):
        task = "Audit a video walkthrough with narration, captions and pacing."
        topics = udi.selected_topics(task, "audit")
        self.assertIn("audio", topics)
        self.assertIn("accessibility", topics)
        self.assertIn("motion", topics)
        self.assertNotIn("content", topics)
        self.assertEqual(udi._task_matched_retrieval_terms(task, "audio"), ["narration", "captions"])
        self.assertEqual(udi._task_matched_retrieval_terms(task, "accessibility"), ["captions"])
        self.assertEqual(udi._task_matched_retrieval_terms(task, "motion"), [])

    def test_video_about_software_is_not_misclassified_as_software_implementation(self):
        task = "Audit a video walkthrough showing a race condition and concurrent approvals with captions and narration."
        name, _ = udi.artifact_guidance(task)
        self.assertEqual(name, "video / reel / motion / audio")
        topics = udi.selected_topics(task, "audit")
        self.assertIn("motion", topics)
        self.assertIn("audio", topics)
        self.assertNotIn("frontend", topics)
        self.assertNotIn("interaction", topics)
        caption_fix_name, _ = udi.artifact_guidance("Fix captions and narration timing in this video.")
        self.assertEqual(caption_fix_name, "video / reel / motion / audio")
        engineering_name, _ = udi.artifact_guidance("Fix a backend race condition and add integration tests.")
        self.assertEqual(engineering_name, "software engineering / systems implementation")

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
