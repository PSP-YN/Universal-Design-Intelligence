# Claim review — A Web for Everyone, Chapter 8: Plain Language

**Date:** 2026-12-07  
**Review type:** assistant-assisted, selected-claim comparison  
**Source:** Sarah Horton and Whitney Quesenbery, *A Web for Everyone: Designing Accessible User Experiences* (2014), supplied PDF. Chapter opener: physical p. 144 (printed p. 125); chapter body: physical pp. 146–166 (printed pp. 127–147). Printed-page locators were checked against the extracted source text and the chapter-opening image verification register.  
**Decision vocabulary:** retain, qualify or reject as a universal rule. This is not human editorial acceptance or a product content audit.

## Claim decisions

### 1. Plain language is a task-outcome standard, not a fixed reading level or style
- **Source locator:** physical pp. 146–148 (printed pp. 127–129), “How Plain Language Supports Accessibility” and the audience-oriented definition.
- **Source claim:** content works when its intended readers can find what they need, understand it and act appropriately; what counts as plain depends on audience and context.
- **Decision:** **Retain.** This behavioral framing is stronger than equating plain language with short words, low syllable counts or a single grade level. Comprehension and successful action must be checked against the intended task and audience.
- **Current cross-check:** WCAG 2.2 Guideline 3.1 is “Readable,” but not every plain-language recommendation is a normative WCAG requirement. SC 3.1.5 Reading Level is Level AAA and applies when text requires reading ability beyond lower secondary education; it requires supplemental content or an alternative at the specified level.
- **Acceptance tests:** representative intended users can locate key information, explain its meaning and complete the intended action; testing includes unfamiliar terms, interrupted/scanning use and relevant language proficiency; task success and comprehension are recorded separately from subjective preference.

### 2. Write for the audience without removing necessary technical precision
- **Source locator:** physical pp. 149–151 (printed pp. 130–132), “Write for your audience” and “Follow plain language guidelines for writing content.”
- **Source claim:** plain language does not mean oversimplifying or “dumbing down”; use vocabulary the audience understands, organize from the reader’s perspective, state conditions before outcomes, put instructions in execution order, use meaningful headings, address readers directly and favor active verbs.
- **Decision:** **Retain with qualification.** These are useful editing heuristics, not absolute grammar rules. Passive voice is sometimes appropriate when the actor is unknown, irrelevant or less important than the action/result. Short sentences can still be ambiguous; technical terms may be essential and should be explained rather than deleted.
- **Current cross-check:** WCAG 2.2 SC 2.4.6 (Headings and Labels, AA) requires headings and labels to describe topic or purpose. SC 3.1.3 (Unusual Words, AAA) concerns a mechanism for identifying definitions of unusual/restricted terms; it does not require removing domain terminology. SC 3.1.5 is AAA, not an AA plain-language mandate.
- **Acceptance tests:** each page or task has a stated audience and purpose; essential technical terms are retained with concise explanations or links; conditions and prerequisites appear before dependent instructions; steps are in actual completion order; headings accurately describe their sections; edited content is checked for changed meaning.

### 3. Structure content for scanning while preserving a coherent reading sequence
- **Source locator:** physical pp. 151–155 (printed pp. 132–136), instruction order, chunking, headings, lists, whole-page scanning, layered detail and semantic markup.
- **Source claim:** organize information in logical chunks; use meaningful headings and correctly marked-up lists; place keywords and context where readers can find them; offer concise summaries before detail when useful.
- **Decision:** **Retain.** Scannability is not a license to fragment every sentence into bullets or make headings visually prominent without semantic structure. The content must remain coherent in linear reading, keyboard navigation and assistive-technology output. Progressive disclosure is only helpful when the revealed content and its trigger are understandable and operable.
- **Current cross-check:** WCAG 2.2 SC 1.3.1 (Info and Relationships, A), 1.3.2 (Meaningful Sequence, A), 2.4.6 (Headings and Labels, AA), and 2.4.10 (Section Headings, AAA; retained in WCAG 2.2) cover programmatic relationships, meaningful sequence, descriptive headings and section headings at their respective levels.
- **Acceptance tests:** heading hierarchy matches the content; lists and tables use native semantics; content order remains meaningful with CSS disabled and when read linearly; headings and lists are navigable by assistive technology; summaries do not contradict or omit material qualifications in the full content.

### 4. Interface language, links and instructions are part of the content system
- **Source locator:** physical pp. 153–160 (printed pp. 134–141), supporting users through tasks, meaningful links, combined image/text links, link purpose and terminology definitions.
- **Source claim:** menus, titles, links, field labels, prompts and instructions must work together; link text should identify its destination; technical terms and abbreviations need explanations where readers may not know them.
- **Decision:** **Retain and update.** Link labels should be meaningful in context and should not depend on a tooltip/title attribute as the only explanation. Repeated “read more” labels are weak when links cannot be distinguished. However, WCAG 2.2 SC 2.4.4 permits link purpose to be determined from the link together with its programmatically determined context; link text alone is the stronger AAA criterion SC 2.4.9, not the AA requirement.
- **Current cross-check:** SC 2.4.4 Link Purpose (In Context, A); SC 2.4.9 Link Purpose (Link Only, AAA); SC 3.3.2 Labels or Instructions (A); SC 3.1.1 Language of Page (A) and 3.1.2 Language of Parts (AA). SC 3.1.3 Unusual Words and 3.1.4 Abbreviations are AAA.
- **Acceptance tests:** link purpose is understandable from its text and programmatically associated context; links in repeated lists are distinguishable; form controls have persistent labels and necessary instructions; page language and passages in other languages are programmatically identified; definitions/expansions are available where required by the target conformance level and useful to the audience.

### 5. Readability formulas are screening signals, not evidence that readers understand
- **Source locator:** physical pp. 161–163 (printed pp. 142–144), “Don’t rely on readability formulas” and “Usability test your content.”
- **Source claim:** formulas based on word/syllable and sentence length cannot measure whether the audience understands or can use the information; they can serve as an early warning. Test real content, not placeholder text.
- **Decision:** **Retain.** Readability metrics can flag potentially dense copy but cannot replace comprehension testing, domain review or task-based evaluation. Do not treat a favorable grade score as proof of accessibility or correctness.
- **Current cross-check:** WCAG 2.2 SC 3.1.5 AAA provides a specific threshold and alternative-content requirement, but it is not a general endorsement of a single automated readability formula. The W3C Understanding document explains the criterion and notes the need to assess text in relation to education level; it is informative guidance, not an extra normative criterion.
- **Acceptance tests:** use readability scores only as triage; inspect jargon, ambiguity, sentence relationships and factual accuracy manually; test representative users on real content and realistic tasks; measure whether users find, understand and correctly act on key information.

### 6. Plain-language summaries are useful alternatives, but must preserve essential meaning
- **Source locator:** physical pp. 159–163 (printed pp. 140–144), “Provide plain language summaries of complex content,” Easy Read discussion and readability formulas.
- **Source claim:** where complex material cannot be made sufficiently plain, offer a simplified summary or alternative and plan its placement so it is discoverable but not intrusive.
- **Decision:** **Retain with safeguards.** A summary can improve access, but it must not replace the authoritative full explanation when qualifications, risks, eligibility conditions or technical detail matter. Label the summary and preserve a clear path to the complete material. Avoid presenting Easy Read's particular font/point-size prescriptions as universal rules.
- **Current cross-check:** WCAG 2.2 SC 3.1.5 (Reading Level, AAA) explicitly allows supplemental content or a version that does not require reading ability beyond lower secondary education when the criterion's threshold is exceeded. The W3C sufficient techniques include text summaries, illustrations, spoken versions, easier text and sign-language versions; these are techniques, not individually mandatory formats.
- **Acceptance tests:** summary is clearly identified, accurate and consistent with the full content; critical exceptions and risks are not hidden; users can locate the complete source; summary is tested with intended readers; alternate formats are chosen based on user need, not a one-size-fits-all assumption.

## Standards interpretation

- WCAG 2.2 SC 3.1.1 is Level A, SC 3.1.2 is Level AA, and SC 3.1.3–3.1.6 are Level AAA. In particular, Reading Level (3.1.5) is AAA; it must not be represented as an AA requirement.
- WCAG does not require every page to use short sentences, active voice, a particular readability score or a simplified alternative. These can be good design/content practices. Conformance claims must be tied to the exact success criterion and level.
- SC 2.4.4 (A) permits link purpose from text plus programmatically determined context; SC 2.4.9 (AAA) requires link purpose from link text alone, except where its exceptions apply.
- WAI Understanding documents explain success criteria and are informative, not normative additions to WCAG. The source book is from 2014 and maps to WCAG 2.0; this review updates mappings to WCAG 2.2.

## Source and standards references

- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), especially SC 1.3.1, 1.3.2, 2.4.4, 2.4.6, 2.4.9, 3.1.1–3.1.5 and 3.3.2.
- W3C WAI, [Understanding SC 3.1.5: Reading Level](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html).
- W3C WAI, [Understanding Guideline 3.1: Readable](https://www.w3.org/WAI/WCAG22/Understanding/readable.html).
- W3C WAI, [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/), which identifies Understanding documents as informative rather than normative.

## Scope, limitations and disposition

- Six selected claim areas were compared against the supplied PDF text layer; this is not a line-by-line review of the full chapter or a complete visual audit of its figures.
- The supplied source is from 2014. Historical literacy statistics, examples, external links and named websites are not reused as current evidence.
- No product content audit, readability measurement, assistive-technology workflow or user study was performed. Acceptance criteria above are proposed tests, not passed results.
- This is the eighth assistant-assisted CORE-07 pilot. The review manifest’s human claim-review states remain not_started; reviewer, date and owner acceptance are not fabricated.
