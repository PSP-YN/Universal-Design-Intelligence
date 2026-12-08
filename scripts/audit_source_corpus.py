#!/usr/bin/env python3
"""Audit the private UDI source corpus and build a non-copyrighted chapter locator register.

The report stores bibliographic identifiers, chapter headings, file/section locators,
coverage state and integrity checks only. It never copies book body text into Git.
"""
from __future__ import annotations
import argparse, re, sqlite3, subprocess, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / 'research' / 'udi-knowledge.sqlite3'
# Machine-generated findings are separate from the human-curated locator register.
DEFAULT_OUTPUT = ROOT / 'research' / 'generated' / 'SOURCE-CORPUS-AUDIT.md'
CURATED_REGISTER = ROOT / 'research' / 'notes' / 'CHAPTER-LOCATOR-REGISTER.md'
OCR_DIR = ROOT / 'research' / 'extracted' / 'don-norman-ocr'
ROMANS = {'I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX'}
WORDS = {'ONE','TWO','THREE','FOUR','FIVE','SIX','SEVEN','EIGHT','NINE','TEN','ELEVEN','TWELVE','THIRTEEN','FOURTEEN','FIFTEEN','SIXTEEN','SEVENTEEN','EIGHTEEN','NINETEEN','TWENTY'}
HEAD = re.compile(r'^\s*(CHAPTER|Chapter)\s+([A-Z]+|\d+|[IVX]+)\s*[:.]?\s*(.*?)\s*$', re.I)

MANUAL_TOC = {
 'Nudge_Richard_H_Thaler': [
  ('Chapter 8 — Econs and Humans: Why Nudges Can Help','PDF physical page 24; section/chapter heading image checked')],
 'The_Elements_of_Typographic': [
  ('Chapter 1 — The Grand Design','PDF physical page 16; printed p. 17; chapter-opener image checked'),
  ('Chapter 2 — Rhythm & Proportion','PDF physical page 24; printed p. 25; chapter-opener image checked'),
  ('Chapter 3 — Harmony & Counterpoint','PDF physical page 44; printed p. 45; chapter-opener image checked'),
  ('Chapter 4 — Structural Forms & Devices','PDF physical page 60; printed p. 61; chapter-opener image checked'),
  ('Chapter 5 — Analphabetic Symbols','PDF physical page 74; printed p. 75; chapter-opener image checked'),
  ('Chapter 6 — Choosing & Combining Type','PDF physical page 92; printed p. 93; chapter-opener image checked'),
  ('Chapter 7 — Historical Interlude','PDF physical page 118; printed p. 119; chapter-opener image checked'),
  ('Chapter 8 — Shaping the Page','PDF physical page 142; printed p. 143; chapter-opener image checked'),
  ('Chapter 9 — The State of the Art','PDF physical page 178; printed p. 179; chapter-opener image checked'),
  ('Chapter 10 — Grooming the Font','PDF physical page 197; printed p. 198; chapter-opener image checked'),
  ('Chapter 11 — Prowling the Specimen Books','PDF physical page 208; printed p. 209; chapter-opener image checked')],
 'Observing_the_user_experience': [
  ('Chapter 1 — Introduction','PDF physical page 19; chapter-opener image checked'),
  ('Chapter 2 — Do a Usability Test Now!','PDF physical page 27; chapter-opener image checked'),
  ('Chapter 3 — Balancing Needs through Iterative Development','PDF physical page 37; chapter-opener image checked'),
  ('Chapter 4 — Research Planning','PDF physical page 63; chapter-opener image checked'),
  ('Chapter 5 — Competitive Research','PDF physical page 89; chapter-opener image checked'),
  ('Chapter 6 — Universal Tools: Recruiting and Interviewing','PDF physical page 111; chapter-opener image checked'),
  ('Chapter 7 — Focus Groups','PDF physical page 157; chapter-opener image checked'),
  ('Chapter 8 — More Than Words: Object-Based Techniques','PDF physical page 195; chapter-opener image checked'),
  ('Chapter 9 — Field Visits: Learning from Observation','PDF physical page 227; chapter-opener image checked'),
  ('Chapter 10 — Diary Studies','PDF physical page 259; chapter-opener image checked'),
  ('Chapter 11 — Usability Tests','PDF physical page 289; chapter-opener image checked'),
  ('Chapter 12 — Surveys','PDF physical page 343; chapter-opener image checked'),
  ('Chapter 13 — Global and Cross-Cultural Research','PDF physical page 401; chapter-opener image checked'),
  ('Chapter 14 — Others’ Hard Work: Published Information and Consultants','PDF physical page 421; chapter-opener image checked'),
  ('Chapter 15 — Analyzing Qualitative Data','PDF physical page 439; chapter-opener image checked'),
  ('Chapter 16 — Automatically Gathered Information: Usage Data and Customer Feedback','PDF physical page 469; chapter-opener image checked'),
  ('Chapter 17 — Research into Action: Representing Insights as Deliverables','PDF physical page 495; chapter-opener image checked'),
  ('Chapter 18 — Reports, Presentations, and Workshops','PDF physical page 547; chapter-opener image checked'),
  ('Chapter 19 — Creating a User-Centered Corporate Culture','PDF physical page 575; chapter-opener image checked')],
 'Learning_React': [
  ('Chapter 1 — Welcome to React','PDF physical page 20; chapter-opener image checked'),
  ('Chapter 2 — JavaScript for React','PDF physical page 30; chapter-opener image checked'),
  ('Chapter 3 — Functional Programming with JavaScript','PDF physical page 68; chapter-opener image checked'),
  ('Chapter 4 — How React Works','PDF physical page 109; chapter-opener image checked'),
  ('Chapter 5 — React with JSX','PDF physical page 130; chapter-opener image checked'),
  ('Chapter 6 — React State Management','PDF physical page 171; chapter-opener image checked'),
  ('Chapter 7 — Enhancing Components with Hooks','PDF physical page 221; chapter-opener image checked'),
  ('Chapter 8 — Incorporating Data','PDF physical page 262; chapter-opener image checked'),
  ('Chapter 9 — Suspense','PDF physical page 331; chapter-opener image checked'),
  ('Chapter 10 — React Testing','PDF physical page 366; chapter-opener image checked'),
  ('Chapter 11 — React Router','PDF physical page 415; chapter-opener image checked'),
  ('Chapter 12 — React and the Server','PDF physical page 437; chapter-opener image checked')],
 'Designing_Data_Intensive_Applications': [
  ('Chapter 1 — Reliable, Scalable, and Maintainable Applications','TOC printed p. 3'),
  ('Chapter 2 — Data Models and Query Languages','TOC printed p. 27'),
  ('Chapter 3 — Storage and Retrieval','TOC printed p. 69'),
  ('Chapter 4 — Encoding and Evolution','TOC printed p. 111'),
  ('Chapter 5 — Replication','TOC printed p. 151'),
  ('Chapter 6 — Partitioning','TOC printed p. 199'),
  ('Chapter 7 — Transactions','TOC printed p. 221'),
  ('Chapter 8 — The Trouble with Distributed Systems','TOC printed p. 273'),
  ('Chapter 9 — Consistency and Consensus','TOC printed p. 321'),
  ('Chapter 10 — Batch Processing','TOC printed p. 389'),
  ('Chapter 11 — Stream Processing','TOC printed p. 439'),
  ('Chapter 12 — The Future of Data Systems','TOC printed p. 489')],
 'Thinking_with_Types': [
  ('Chapter 1 — The Algebra Behind Types','TOC printed p. 7'),('Chapter 2 — Terms, Types and Kinds','TOC printed p. 19'),('Chapter 3 — Variance','TOC printed p. 35'),('Chapter 4 — Working with Types','TOC printed p. 43'),('Chapter 5 — Constraints and GADTs','TOC printed p. 51'),('Chapter 6 — Rank-N Types','TOC printed p. 61'),('Chapter 7 — Existential Types','TOC printed p. 71'),('Chapter 8 — Roles','TOC printed p. 85'),('Chapter 9 — Associated Type Families','TOC printed p. 97'),('Chapter 10 — First Class Families','TOC printed p. 107'),('Chapter 11 — Extensible Data','TOC printed p. 119'),('Chapter 12 — Custom Type Errors','TOC printed p. 133'),('Chapter 13 — Generics','TOC printed p. 141'),('Chapter 14 — Indexed Monads','TOC printed p. 169'),('Chapter 15 — Dependent Types','TOC printed p. 181')],
 'CSS_The_Definitive_Guide': [
  ('Chapter 1 — CSS Fundamentals','PDF physical page 15; chapter heading verified in extracted text'),
  ('Chapter 2 — Selectors','PDF physical page 43; chapter heading verified in extracted text'),
  ('Chapter 3 — Pseudo-Class and -Element Selectors','PDF physical page 89; chapter heading verified in extracted text'),
  ('Chapter 4 — Specificity, Inheritance, and the Cascade','PDF physical page 170; chapter heading verified in extracted text'),
  ('Chapter 5 — Values and Units','PDF physical page 199; chapter heading verified in extracted text'),
  ('Chapter 6 — Basic Visual Formatting','PDF physical page 270; chapter heading verified in extracted text'),
  ('Chapter 7 — Padding, Borders, Outlines, and Margins','PDF physical page 356; chapter heading verified in extracted text'),
  ('Chapter 8 — Backgrounds','PDF physical page 456; chapter heading verified in extracted text'),
  ('Chapter 9 — Gradients','PDF physical page 525; chapter heading verified in extracted text'),
  ('Chapter 10 — Floating and Positioning','PDF physical page 581; chapter heading verified in extracted text'),
  ('Chapter 11 — Flexible Box Layout','PDF physical page 653; chapter heading verified in extracted text'),
  ('Chapter 12 — Grid Layout','PDF physical page 771; chapter heading verified in extracted text'),
  ('Chapter 13 — Table Layout in CSS','PDF physical page 882; chapter heading verified in extracted text'),
  ('Chapter 14 — Fonts','PDF physical page 927; chapter heading verified in extracted text'),
  ('Chapter 15 — Text Properties','PDF physical page 1030; chapter heading verified in extracted text'),
  ('Chapter 16 — Lists and Generated Content','PDF physical page 1116; chapter heading verified in extracted text'),
  ('Chapter 17 — Transforms','PDF physical page 1188; chapter heading verified in extracted text'),
  ('Chapter 18 — Transitions','PDF physical page 1241; chapter heading verified in extracted text'),
  ('Chapter 19 — Animation','PDF physical page 1285; chapter heading verified in extracted text'),
  ('Chapter 20 — Filters, Blending, Clipping, and Masking','PDF physical page 1352; chapter heading verified in extracted text'),
  ('Chapter 21 — CSS At-Rules','PDF physical page 1439; chapter heading verified in extracted text')],
 'Dont_Make_Me_Think': [
  ('Chapter 1 — Don’t make me think!','PDF physical page 29; chapter heading verified in extracted text'),
  ('Chapter 2 — How we really use the Web','PDF physical page 38; chapter heading verified in extracted text'),
  ('Chapter 3 — Billboard Design 101','PDF physical page 47; chapter heading verified in extracted text'),
  ('Chapter 4 — Animal, Vegetable, or Mineral?','PDF physical page 68; chapter heading verified in extracted text'),
  ('Chapter 5 — Omit words','PDF physical page 75; chapter heading verified in extracted text'),
  ('Chapter 6 — Street signs and Breadcrumbs','PDF physical page 81; chapter heading verified in extracted text'),
  ('Chapter 7 — The Big Bang Theory of Web Design','PDF physical page 110; chapter heading verified in extracted text'),
  ('Chapter 8 — The Farmer and the Cowman Should Be Friends','PDF physical page 128; chapter heading verified in extracted text'),
  ('Chapter 9 — Usability testing on 10 cents a day','PDF physical page 135; chapter heading verified in extracted text'),
  ('Chapter 10 — Mobile: It’s not just a city in Alabama anymore','PDF physical page 168; chapter heading verified in extracted text'),
  ('Chapter 11 — Usability as common courtesy','PDF physical page 194; chapter heading verified in extracted text'),
  ('Chapter 12 — Accessibility and you','PDF physical page 203; chapter heading verified in extracted text'),
  ('Chapter 13 — Guide for the perplexed','PDF physical page 213; chapter heading verified in extracted text')],
 'Designing_User_Interfaces': [
  ('Chapter 1 — Definition of the User Interface','PDF physical page 24; chapter heading verified in extracted text'),
  ('Chapter 2 — The Web and Graphic User Interfaces','PDF physical page 41; chapter heading verified in extracted text'),
  ('Chapter 3 — Explanation to Typography','PDF physical page 91; chapter heading verified in extracted text'),
  ('Chapter 4 — Visual Design Basics','PDF physical page 125; chapter heading verified in extracted text'),
  ('Chapter 5 — Thinking User Interaction','PDF physical page 172; chapter heading verified in extracted text'),
  ('Chapter 7 — Usability','PDF physical page 284; chapter heading verified in extracted text'),
  ('Chapter 8 — Interface Elements','PDF physical page 305; chapter heading verified in extracted text'),
  ('Chapter 9 — Foreword to E-Commerce','PDF physical page 346; chapter heading verified in extracted text'),
  ('Chapter 10 — Introduction to Figma','PDF physical page 361; chapter heading verified in extracted text'),
  ('Chapter 11 — Building a Shopping Cart','PDF physical page 375; chapter heading verified in extracted text'),
  ('Chapter 12 — Farewell and Future Considerations','PDF physical page 461; chapter heading verified in extracted text')],
 'Inclusive Design': [
  ('Chapter 1 — Designing with Accessibility in Mind','PDF physical page 31; chapter-opener image checked'),
  ('Chapter 2 — If It’s Annoying, It’s Not Accessible','PDF physical page 71; chapter-opener image checked'),
  ('Chapter 3 — Accessible ≠ Inclusive: The Compliance Trap','PDF physical page 104; chapter-opener image checked'),
  ('Chapter 4 — Assistive Technologies and Inclusive Experiences','PDF physical page 144; chapter-opener image checked'),
  ('Chapter 5 — Inclusive Design Research','PDF physical page 191; chapter-opener image checked'),
  ('Chapter 6 — Building Inclusion with Information Architecture and Design Systems','PDF physical page 226; chapter-opener image checked'),
  ('Chapter 7 — Usability Testing: Listening, Learning, and Building Trust','PDF physical page 256; chapter-opener image checked'),
  ('Chapter 8 — Building Inclusive Systems: From Planning to Implementation','PDF physical page 284; chapter-opener image checked'),
  ('Chapter 9 — Designing for a Connected World','PDF physical page 312; chapter-opener image checked'),
  ('Chapter 10 — Gaming and Accessibility','PDF physical page 353; chapter-opener image checked'),
  ('Chapter 11 — Entertainment and Accessibility','PDF physical page 385; chapter-opener image checked'),
  ('Chapter 12 — Beyond the Web, Innovation, the Future, and You!','PDF physical page 422; chapter-opener image checked')],
 'A_Web_for_Everyone': [
  ('Chapter 1 — A Web for Everyone','PDF physical page 20; chapter-opener image checked'),
  ('Chapter 2 — People First: Designing for Differences','PDF physical page 30; chapter-opener image checked'),
  ('Chapter 3 — Clear Purpose: Well-Defined Goals','PDF physical page 54; chapter-opener image checked'),
  ('Chapter 4 — Solid Structure: Built to Standards','PDF physical page 68; chapter-opener image checked'),
  ('Chapter 5 — Easy Interaction: Everything Works','PDF physical page 84; chapter-opener image checked'),
  ('Chapter 6 — Helpful Wayfinding: Guides Users','PDF physical page 106; chapter-opener image checked'),
  ('Chapter 7 — Clean Presentation: Visual Design Supports Meaning','PDF physical page 122; chapter-opener image checked'),
  ('Chapter 8 — Plain Language: Creates a Conversation','PDF physical page 144; chapter-opener image checked'),
  ('Chapter 9 — Accessible Media: Supports All Senses','PDF physical page 168; chapter-opener image checked'),
  ('Chapter 10 — Universal Usability: Creates Delight','PDF physical page 192; chapter-opener image checked'),
  ('Chapter 11 — In Practice: An Integrated Process','PDF physical page 210; chapter-opener image checked'),
  ('Chapter 12 — The Future: Design for All','PDF physical page 228; chapter-opener image checked')],
 'About_Face': [
  ('CH 1 — A Design Process for Digital Products','TOC printed p. 3'),('CH 2 — Understanding the Problem: Design Research','TOC printed p. 31'),('CH 3 — Modeling Users: Personas and Goals','TOC printed p. 61'),('CH 4 — Setting the Vision: Scenarios and Design Requirements','TOC printed p. 101'),('CH 5 — Designing the Product: Framework and Refinement','TOC printed p. 119'),('CH 6 — Creative Teamwork','TOC printed p. 145'),('CH 7 — A Basis for Good Product Behavior','TOC printed p. 167'),('CH 8 — Digital Etiquette','TOC printed p. 179'),('CH 9 — Platform and Posture','TOC printed p. 205'),('CH 10 — Optimizing for Intermediates','TOC printed p. 237'),('CH 11 — Orchestration and Flow','TOC printed p. 249'),('CH 12 — Reducing Work and Eliminating Excise','TOC printed p. 271'),('CH 13 — Metaphors, Idioms, and Affordances','TOC printed p. 299'),('CH 14 — Rethinking Data Entry, Storage, and Retrieval','TOC printed p. 325'),('CH 15 — Preventing Errors and Informing Decisions','TOC printed p. 357'),('CH 16 — Designing for Different Needs','TOC printed p. 379'),('CH 17 — Integrating Visual Design','TOC printed p. 405'),('CH 18 — Designing for the Desktop','TOC printed p. 435'),('CH 19 — Designing for Mobile and Other Devices','TOC printed p. 507'),('CH 20 — Designing for the Web','TOC printed p. 569'),('CH 21 — Design Details: Controls and Dialogs','TOC printed p. 589')],
 'Grid_systems': [
  ('The book; Grid and design philosophy; The typographic grid; Purpose of the grid','TOC section headings; page numbers not legible in supplied scan'),
  ('Sizes of paper; Typographic measuring system; Typeface alphabets; Width of column; Leading; Margin proportions; Page numbers; Body and display faces','TOC section headings; page numbers not legible in supplied scan'),
  ('Construction of the type area; Construction of the grid','TOC section headings; page numbers not legible in supplied scan'),
  ('Type and picture area with 8, 20 and 32 grid fields','TOC section headings; page numbers not legible in supplied scan'),
  ('Photography, illustration and solid tint in the grid system','TOC printed p. 101 for solid tint; preceding entries lack legible page numbers'),
  ('Practical examples','TOC printed p. 104'),('The grid system in corporate identity','TOC printed p. 133'),('The grid in three-dimensional design','TOC printed p. 141'),('Examples of exhibitions','TOC printed p. 149'),('Systems of order in ancient and modern times','TOC printed p. 158'),('Concluding remarks','TOC printed p. 174')],
 'Refactoring_UI': [
  ('Starting from Scratch','TOC printed p. 6'),('Hierarchy is Everything','TOC printed p. 29'),('Layout and Spacing','TOC printed p. 55'),('Designing Text','TOC printed p. 87'),('Working with Color','TOC printed p. 118'),('Creating Depth','TOC printed p. 149'),('Working with Images','TOC printed p. 173'),('Finishing Touches','TOC printed p. 191'),('Leveling Up','TOC printed p. 215')],
 'The_Design_of_Everyday': [
  ('Chapter One — The Psychopathology of Everyday Things','PDF physical p. 15; printed p. 1; chapter opener image checked'),
  ('Chapter Two — The Psychology of Everyday Actions','PDF physical p. 48; printed p. 34; chapter opener image checked'),
  ('Chapter Three — Knowledge in the Head and in the World','PDF physical p. 68; printed p. 54; chapter opener image checked'),
  ('Chapter Four — Knowing What to Do','PDF physical p. 95; printed p. 81; chapter opener image checked'),
  ('Chapter Five — To Err Is Human','PDF physical p. 119; printed p. 105; chapter opener image checked'),
  ('Chapter Six — The Design Challenge','PDF physical p. 155; printed p. 141; chapter opener image checked'),
  ('Chapter Seven — User-Centered Design','PDF physical p. 201; printed p. 187; chapter opener image checked')],
 'The_Mom_Test': [
  ('Chapter One — The Mom Test','PDF physical page 7; chapter heading verified'),('Chapter Two — Avoiding Bad Data','PDF physical page 23; chapter heading verified'),('Chapter Three — Asking Important Questions','PDF physical page 40; chapter heading verified'),('Chapter Four — Keeping It Casual','PDF physical page 55; chapter heading verified'),('Chapter Five — Commitment and Advancement','PDF physical page 62; chapter heading verified'),('Chapter Six — Finding Conversations','PDF physical page 74; chapter heading verified'),('Chapter Seven — Choosing Your Customers','PDF physical page 89; chapter heading verified'),('Chapter Eight — Running the Process','PDF physical page 98; chapter heading verified')],
 'Strategic Writing': [
  ('Chapter 1 — Why: Meet the Goals of People and the Organization','TOC printed p. 1'),('Chapter 2 — Voice: They Recognize You','TOC printed p. 15'),('Chapter 3 — Conversation for Content-First Design','TOC printed p. 37'),('Chapter 4 — Apply UX Text Patterns','TOC printed p. 47'),('Chapter 5 — Edit, Because They Didn’t Go There to Read','TOC printed p. 93'),('Chapter 6 — Measuring UX Content Effectiveness','TOC printed p. 103'),('Chapter 7 — Tools of the UX Writing Trade','TOC printed p. 137'),('Chapter 8 — A 30/60/90-Day Plan','TOC printed p. 149'),('Chapter 9 — What to Do First','TOC printed p. 163')],
 'Web_Performance': [
  ('Chapter 1 — Understanding web performance','TOC printed p. 1'),('Chapter 2 — Using assessment tools','TOC printed p. 22'),('Chapter 3 — Optimizing CSS','TOC printed p. 51'),('Chapter 4 — Understanding critical CSS','TOC printed p. 83'),('Chapter 5 — Making images responsive','TOC printed p. 102'),('Chapter 6 — Going further with images','TOC printed p. 130'),('Chapter 7 — Faster fonts','TOC printed p. 164'),('Chapter 8 — Keeping JavaScript lean and fast','TOC printed p. 196'),('Chapter 9 — Boosting performance with service workers','TOC printed p. 223'),('Chapter 10 — Fine-tuning asset delivery','TOC printed p. 242'),('Chapter 11 — Looking to the future with HTTP/2','TOC printed p. 274'),('Chapter 12 — Automating optimization with gulp','TOC printed p. 303')],
 'Thinking_with_Type': [
  ('Letter; Enlightenment and Abstraction; Monster Fonts; Reform and Revolution; Type as Program; Type as Narrative; Back to Work','TOC printed pp. 10–32'),('Anatomy; Size; Scale; Type Classification; Type Families; Superfamilies; Capitals and Small Capitals; Mixing Typefaces; Numerals; Punctuation; Ornaments; Lettering; Logotypes and Branding; Typefaces on Screen; Bitmap Typefaces; Typeface Design; Modular Letterforms; Font Formats; Font Licensing','TOC printed pp. 36–82'),('Text; Spacing; Linearity; Kerning; Tracking; Line Spacing; Alignment; Vertical Text; Marking Paragraphs; Hierarchy','TOC printed pp. 84–132'),('Grid; Dividing Space; Grid as Program; Return to Universals; Golden Section; Multicolumn Grid; Modular Grid; Data Tables','TOC printed pp. 148–204'),('Spaces and Punctuation; Editing; Editing Hard Copy; Editing Soft Copy; Proofreading; Free Advice','TOC printed pp. 208–218')]
}

CHAPTER_SYNTHESIS_STATE = {
 'Inclusive Design for a Digital World': '12/12 chapter syntheses drafted from the supplied 2025 second-edition PDF text and TOC; all 12 chapter-opening headings and physical-page locators checked against scan images; synthesis claims and examples remain for human review',

 'Designing_Data_Intensive_Applications': '12/12 chapter syntheses drafted from the supplied first-edition text and TOC; printed-page chapter starts transcribed; current implementation cross-checks and human review remain open',
 'Nudge_': '15/15 chapter syntheses drafted from the supplied final-edition text and TOC; Chapter 8 heading checked against PDF scan image at physical page 24; other chapter locators and synthesis claims remain for human review',
 'Thinking_with_Type': '3/3 major-section syntheses drafted from the supplied second-edition text and TOC; printed-page section locators transcribed; visual-example and human review remain open',
 'HTML_CSS_QuickStart': '17/17 chapter syntheses drafted from the supplied EPUB text and TOC; EPUB navigation locators are chapter-level candidates; current standards checks remain separate',
 'Grid_systems': '11 major-section syntheses drafted from the supplied 1981 scan and bilingual TOC; visual example verification remains open',
 'Making_and_Breaking': '17 major-section syntheses drafted from the supplied third-edition EPUB TOC and text; image-example review remains open',
 'Thinking_with_Types': '15/15 chapter syntheses drafted from the supplied first-edition text and TOC; printed-page chapter starts transcribed; current GHC/package checks remain separate',
 'The_Elements_of_Typographic': '11/11 chapter syntheses drafted from the supplied third-edition text and TOC; all 11 chapter-opening headings and physical/printed-page locators checked against scan images; a false interior-page candidate removed; synthesis claims and examples remain for human review',
 'Observing_the_user_experience': '19/19 chapter syntheses drafted; all 19 chapter-opening headings and PDF physical-page locators checked against scan images; three false candidate matches removed; synthesis claims and examples remain for human review',

 'Mapping Experiences': '14/14 chapter syntheses drafted; exact EPUB section locators verified; human review remains open',
 'Lean_UX': '19/19 chapter syntheses drafted; exact EPUB section locators verified; human review remains open',
 'Content Design': '10/10 chapter syntheses drafted; exact EPUB section locators verified; human review remains open',

 'About_Face': '21/21 chapter syntheses drafted; PDF text-layer locators checked; page-image verification and human review remain open',
 'A_Web_for_Everyone': '12/12 chapter syntheses drafted; all 12 chapter-opening headings and PDF physical-page locators compared with scan images; appendix reference-list false positives excluded; synthesis claims remain for human review',
 'CSS_The_Definitive_Guide': '21/21 chapter syntheses drafted; PDF text-layer locators checked; page-image verification and human review remain open',
 'Designing_User_Interfaces': '12/12 chapter syntheses drafted from the supplied 2021 first-edition PDF text and TOC; Chapter 6 text-layer locator recovered at PDF pp. 271–278; page-image and human review remain open',
 'Dont_Make_Me_Think': '13/13 chapter syntheses drafted; PDF text-layer locators checked; page-image verification and human review remain open',
 'Learning_React': '12/12 chapter syntheses drafted; all 12 chapter-opening headings and PDF physical-page locators compared with scan images; false positives from code examples excluded; current React-version review remains separate',
 'Refactoring_UI': '9/9 major sections synthesized; TOC printed-page locators recorded; exact supplied revision remains unverified',
 'Strategic Writing': '9/9 chapter syntheses drafted; TOC printed-page locators recorded; selected physical-page support checked',
 'The_Design_of_Everyday': '7/7 chapter syntheses drafted; all seven OCR-derived chapter headings and PDF physical/printed page mappings compared with chapter-opener images; synthesis claims and examples remain for human review',
 'The_Mom_Test': '8/8 chapter syntheses drafted; PDF chapter-start text locators checked; exact digital edition remains unverified',
 'Web_Performance': '12/12 chapter syntheses drafted; PDF text-layer locators checked; current tool/protocol review remains separate',
}

NOTE_MAP = {
 'A_Web_for_Everyone': ['A-WEB-FOR-EVERYONE-CHAPTER-SYNTHESIS.md','ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md','RESEARCH-ADDENDUM-ACCESSIBILITY-CONTENT-GRID-PERFORMANCE.md'],
 'About_Face': ['ABOUT-FACE-CHAPTER-SYNTHESIS.md','INTERACTION-CHAPTER-NOTES.md'],
 'CSS_The_Definitive_Guide': ['CSS-DEFINITIVE-GUIDE-CHAPTER-SYNTHESIS.md','FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md','CURRENT-CSS-STANDARDS-CROSSCHECK.md'],
 'Content Design': ['CONTENT-DESIGN-CHAPTER-SYNTHESIS.md','RESEARCH-AND-CONTENT-CHAPTER-NOTES.md'],
 'Designing_Data_Intensive_Applications': ['DESIGNING-DATA-INTENSIVE-APPLICATIONS-CHAPTER-SYNTHESIS.md','PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md'],
 'Designing_User_Interfaces': ['DESIGNING-USER-INTERFACES-CHAPTER-SYNTHESIS.md','INTERFACE-PATTERNS-AND-PROTOTYPING-CHAPTER-NOTES.md'],
 'Dont_Make_Me_Think': ['DONT-MAKE-ME-THINK-CHAPTER-SYNTHESIS.md','INTERACTION-CHAPTER-NOTES.md'],
 'Grid_systems': ['GRID-SYSTEMS-IN-GRAPHIC-DESIGN-CHAPTER-SYNTHESIS.md','VISUAL-CRAFT-CHAPTER-NOTES.md','TYPE-AND-GRID-DETAIL-NOTES.md'],
 'HTML_CSS_QuickStart': ['HTML-CSS-QUICKSTART-CHAPTER-SYNTHESIS.md','FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md'],
 'Inclusive Design': ['INCLUSIVE-DESIGN-DIGITAL-WORLD-CHAPTER-SYNTHESIS.md','ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md'],
 'Lean_UX': ['LEAN-UX-CHAPTER-SYNTHESIS.md','RESEARCH-AND-CONTENT-CHAPTER-NOTES.md'],
 'Learning_React': ['FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md'],
 'Making_and_Breaking': ['MAKING-AND-BREAKING-THE-GRID-CHAPTER-SYNTHESIS.md','TYPE-AND-GRID-DETAIL-NOTES.md'],
 'Mapping Experiences': ['MAPPING-EXPERIENCES-CHAPTER-SYNTHESIS.md','RESEARCH-AND-CONTENT-CHAPTER-NOTES.md'],
 'Nudge_': ['NUDGE-FINAL-EDITION-CHAPTER-SYNTHESIS.md','PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md'],
 'Observing_the_user_experience': ['OBSERVING-UX-CHAPTER-SYNTHESIS.md','USER-RESEARCH-METHODS-CHAPTER-NOTES.md'],
 'Refactoring_UI': ['REFRACTORING-UI-CHAPTER-NOTES.md','VISUAL-CRAFT-CHAPTER-NOTES.md'],
 'Strategic Writing': ['RESEARCH-AND-CONTENT-CHAPTER-NOTES.md'],
 'The_Design_of_Everyday': ['DESIGN-OF-EVERYDAY-THINGS-CHAPTER-SYNTHESIS.md','INTERACTION-CHAPTER-NOTES.md'],
 'The_Elements_of_Typographic': ['ELEMENTS-OF-TYPOGRAPHIC-STYLE-CHAPTER-SYNTHESIS.md','TYPE-AND-GRID-DETAIL-NOTES.md','VISUAL-CRAFT-CHAPTER-NOTES.md'],
 'The_Mom_Test': ['PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md'],
 'Thinking_with_Type': ['THINKING-WITH-TYPE-CHAPTER-SYNTHESIS.md','VISUAL-CRAFT-CHAPTER-NOTES.md','TYPE-AND-GRID-DETAIL-NOTES.md'],
 'Thinking_with_Types': ['THINKING-WITH-TYPES-CHAPTER-SYNTHESIS.md','PRODUCT-DISCOVERY-ETHICS-AND-RELIABILITY-NOTES.md'],
 'Web_Performance': ['FRONTEND-FOUNDATIONS-CHAPTER-NOTES.md','CURRENT-FRONTEND-STANDARDS-CROSSCHECK.md'],
}

def norm(s: str) -> str:
    return re.sub(r'\s+', ' ', s.replace('\u200b',' ').replace('\ufeff',' ')).strip()

def pdf_chapters(path: Path, source_name: str) -> list[tuple[str,str]]:
    for prefix, entries in MANUAL_TOC.items():
        if source_name.startswith(prefix): return entries
    pages: list[str] = []
    if source_name.startswith('The_Design_of_Everyday') and OCR_DIR.exists():
        files = sorted(OCR_DIR.glob('page-*.txt'))
        pages = [p.read_text(errors='ignore') for p in files]
    else:
        proc = subprocess.run(['pdftotext','-layout',str(path),'-'],capture_output=True,text=True,errors='replace')
        pages = proc.stdout.split('\f')
    found: list[tuple[str,str]] = []
    seen: set[str] = set()
    for page_no, page in enumerate(pages, start=1):
        lines = [norm(x) for x in page.splitlines() if norm(x)]
        # Skip contents/summary pages and pages dominated by cross-references.
        chapter_mentions = len(re.findall(r'\bchapter\s+(?:[0-9]+|[IVX]+|one|two|three|four|five|six|seven|eight|nine|ten)\b', page, re.I))
        if chapter_mentions > 2 or re.search(r'(?i)table of contents|contents\s*$', page[:1200]): continue
        # A chapter title is normally in the first few lines of its physical page.
        for i, line in enumerate(lines[:10]):
            m = HEAD.match(line)
            if not m:
                continue
            number, title = m.group(2).upper(), m.group(3).strip(' :—-')
            if number not in WORDS and not number.isdigit() and number not in ROMANS:
                continue
            if title and (not title[0].isupper() or title.lower().startswith(('provides ', 'covers ', 'discusses ', 'explores ', 'we ', 'it ')) or re.search(r'\bchapter\s+\d+|\bsee chapter\b', title, re.I) or title.endswith((',', '.', ';', ':')) or len(title) > 82):
                continue
            if not title and i + 1 < len(lines):
                nxt = lines[i+1]
                if len(nxt) < 120 and not HEAD.match(nxt): title = nxt
            key = f'{number}:{title.casefold()}'
            if key in seen: continue
            seen.add(key)
            label = f'Chapter {number}' + (f' — {title}' if title else '')
            found.append((label, f'candidate PDF physical page {page_no} (verify against page image)'))
            break
    return found

def epub_chapters(path: Path) -> list[tuple[str,str]]:
    with zipfile.ZipFile(path) as z:
        ncx = next((n for n in z.namelist() if n.endswith('.ncx')), None)
        if ncx:
            root = ET.fromstring(z.read(ncx))
            found=[]
            for np in root.iter():
                if not np.tag.endswith('navPoint'): continue
                label = next((norm(t.text or '') for t in np.iter() if t.tag.endswith('text') and (t.text or '').strip()), '')
                src = next((c.attrib.get('src','') for c in np.iter() if c.tag.endswith('content')), '')
                if label and (re.match(r'^(chapter|part|introduction|appendix)\b',label,re.I) or np.attrib.get('playOrder') == '1'):
                    found.append((label, f'EPUB section {src or "NCX entry"}'))
            # Keep only the first instance of each exact title/path pair.
            return list(dict.fromkeys(found))
        # EPUB3 nav document fallback.
        nav = next((n for n in z.namelist() if n.endswith(('.xhtml','.html')) and 'nav' in n.lower()),None)
        if nav:
            root=ET.fromstring(z.read(nav)); return [(norm(' '.join(e.itertext())),f'EPUB nav {nav}') for e in root.iter() if e.tag.endswith('a') and norm(' '.join(e.itertext()))]
    return []

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path, default=DEFAULT_OUTPUT, help='generated audit path; defaults to research/generated/SOURCE-CORPUS-AUDIT.md')
    args=ap.parse_args()
    output_path = args.output.resolve()
    if output_path == CURATED_REGISTER.resolve():
        raise SystemExit('Refusing to write generated audit output over the curated locator register; choose another path.')
    if not DB.exists(): raise SystemExit(f'Missing local private index: {DB}')
    con=sqlite3.connect(DB)
    try:
        integrity=con.execute('PRAGMA integrity_check').fetchone()[0]
        rows=con.execute('SELECT source, format, text_file, words FROM sources ORDER BY source').fetchall()
        passages=con.execute('SELECT count(*) FROM passages').fetchone()[0]
    finally:
        con.close()
    sections=[]; missing=[]; total_words=0; total_chapters=0; no_toc=[]
    for source,fmt,text_file,words in rows:
        source_path=ROOT/source; extracted=ROOT/text_file
        total_words += words or 0
        if not source_path.exists() or not extracted.exists():
            missing.append(source); continue
        if fmt.upper()=='PDF': chapters=pdf_chapters(source_path,source)
        else: chapters=epub_chapters(source_path)
        total_chapters += len(chapters)
        if not chapters: no_toc.append(source)
        note_files=[]
        for prefix,names in NOTE_MAP.items():
            if source.startswith(prefix): note_files=names; break
        present=[n for n in note_files if (ROOT/'research'/'notes'/n).exists()]
        state=CHAPTER_SYNTHESIS_STATE.get(next((prefix for prefix in CHAPTER_SYNTHESIS_STATE if source.startswith(prefix)), ''), 'Selected source synthesis exists; chapter-level coverage is partial' if present else 'No source-specific chapter synthesis located')
        section=[f'### {source}',f'- Format: {fmt}; extracted words: {words:,}; extracted text: `{text_file}`',f'- Existing synthesis: {", ".join(f"`research/notes/{n}`" for n in present) if present else "none located"}',f'- Coverage state: **{state}**']
        if chapters:
            section.append('- Chapter/section locators (manual TOC transcription where available; otherwise candidate heading extraction; not a claim that every entry has been read):')
            section.extend(f'  - {title} — {loc}' for title,loc in chapters)
        else:
            section.append('- Chapter locator extraction: **manual TOC transcription required**; no reliable heading list was detected automatically.')
        sections.append('\n'.join(section))
    report='''# Private Source Corpus — Chapter Locator and Synthesis Register

Generated by `scripts/audit_source_corpus.py` from the private local source files and SQLite index. The report contains chapter headings and locators only; it does not reproduce book text. Re-run after changing the local corpus:

```bash
python3 scripts/audit_source_corpus.py
```

## Audit summary

- Source files indexed: **{sources}**
- Extracted words recorded in index: **{words:,}**
- Searchable passages: **{passages:,}**
- SQLite integrity: **{integrity}**
- Chapter/section locators detected: **{chapters}**
- Sources missing a file or extraction: **{missing_count}**
- Sources requiring manual TOC transcription: **{no_toc_count}**

## Locator interpretation

- PDF physical page candidates are 1-based positions in the supplied PDF; they are not printed page numbers and require a page-image check before citation.
- `TOC printed p.` entries are printed-page locators transcribed from the supplied table of contents; they are not PDF physical page indices.
- EPUB locators use the NCX navigation target or spine file, not print pagination.
- OCR-derived Norman chapter titles are provisional until checked against the scanned page image.
- A detected or transcribed heading is a locator aid, not evidence that its chapter has been synthesized or reviewed.
- Chapter-synthesis status distinguishes drafted coverage, text-layer locator checks, unresolved scan-image checks and human review. No source is promoted to fully reviewed by this generator.

## Source-by-source register

{sections}

## Missing or incomplete inputs

{missing_list}

## Review standard

For a chapter to count as **synthesized**, its entry must contain an original concise summary, applicable design/engineering implications, limitations or counterexamples, and at least one verified source locator. For it to count as **reviewed**, a human must verify the summary against the source page/section. TOC extraction alone does not satisfy either standard.
'''.format(sources=len(rows),words=total_words,passages=passages,integrity=integrity,chapters=total_chapters,missing_count=len(missing),no_toc_count=len(no_toc),sections='\n\n'.join(sections),missing_list='\n'.join(f'- `{x}`' for x in (missing+no_toc)) if missing or no_toc else '- None.')
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding='utf-8')
    print(f'Wrote {output_path.relative_to(ROOT) if output_path.is_relative_to(ROOT) else output_path}')
    print(f'Sources={len(rows)} words={total_words:,} passages={passages:,} chapter_locators={total_chapters} no_toc={len(no_toc)} missing={len(missing)} sqlite={integrity}')
    return 1 if integrity!='ok' or missing else 0
if __name__=='__main__': raise SystemExit(main())
