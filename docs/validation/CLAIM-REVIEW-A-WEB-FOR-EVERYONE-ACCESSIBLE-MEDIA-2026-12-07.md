# Claim review — A Web for Everyone, Chapter 9: Accessible Media (2026-12-07)

**Review type:** assistant-assisted, selected-claim source comparison and current-standard cross-check.  
**Source:** Sarah Horton and Whitney Quesenbery, *A Web for Everyone: Designing Accessible User Experiences* (2014), supplied PDF.  
**Source locator:** Chapter 9 opener, PDF physical p. 168 (printed p. 149); reviewed media-design material at PDF physical pp. 170–185 (printed pp. 151–166). The full chapter locator extends through printed p. 170 (physical p. 189). Locators are from the supplied PDF text layer and existing chapter-opener image verification.  
**Review boundary:** seven selected claim areas, not a line-by-line audit of every paragraph, figure, caption, external reference or historical product in the chapter.

## Decision summary

| # | Claim area | Decision | Current standards / qualification |
|---|---|---|---|
| 1 | Redundant sensory cues; do not rely on color or visual location alone | Retain, clarify | WCAG 2.2 SC 1.4.1 Use of Color (A); SC 1.3.3 Sensory Characteristics (A) |
| 2 | Alternative text should express purpose and context, not merely describe pixels | Retain | SC 1.1.1 Non-text Content (A); meaningful purpose is context-dependent |
| 3 | Decorative images and functional/linked images need different alternatives | Retain, qualify | SC 1.1.1 (A); empty alt is appropriate for decorative images, not meaningful content |
| 4 | Complex diagrams/charts need a usable extended text equivalent | Retain, modernize | SC 1.1.1 (A); use adjacent/linked structured text, not obsolete `longdesc` as the default |
| 5 | Captions, audio description and transcripts serve different access needs | Retain, correct terminology | SC 1.2.1–1.2.5 (A/AA); a transcript alone does not replace synchronized captions for prerecorded synchronized media |
| 6 | Caption quality requires synchronization, meaningful sound cues and speaker identification; ASR needs review | Retain | SC 1.2.2 (A), 1.2.4 (AA); WCAG defines the required outcome, not a single caption-authoring workflow |
| 7 | Dynamic media controls matter; sign-language interpretation is valuable but AAA | Qualify | SC 2.2.2 (A), 2.3.1 (A), 1.4.2 (A), 1.2.6 (AAA) |

## Claim-level findings

### 1. Redundant sensory cues — retain

**Source:** printed pp. 152–154; PDF physical pp. 171–173. The chapter says not to use color alone, recommends adding position, shape or words, and warns against instructions such as “click the green button” or references to a heading's visual location.

**Assessment:** The core principle is current. WCAG 2.2 SC 1.4.1 (Level A) prohibits color as the only visual means of conveying information, indicating an action, prompting a response or distinguishing an element. SC 1.3.3 (Level A) separately addresses instructions that rely solely on sensory characteristics such as shape, size, visual location, orientation or sound. These criteria are related but not interchangeable. The book's examples are sound practical advice; the exact conformance test depends on the interface and whether the cue is programmatically available or duplicated in text.

**Acceptance checks:** In grayscale and with color-vision simulation, status/action meaning remains identifiable; instructions name controls by stable labels rather than color/location alone; non-color cues are visible and understandable.

### 2. Context-sensitive alternative text — retain

**Source:** printed pp. 154–157; PDF physical pp. 173–176. The red-fox example demonstrates that the same image may need a short subject label, a place-specific identification or a fuller description depending on the surrounding content and task. The chapter warns against irrelevant over-description and file-name substitution.

**Assessment:** This is a strong enduring principle. WCAG 2.2 SC 1.1.1 (Level A) requires text alternatives serving equivalent purpose, with specific exceptions and cases (including controls and time-based media). It does not prescribe a universal alt-text length or a single formula. The author must decide what information the image contributes in context. An alt string that repeats nearby text without adding value can create noise; a generic label can omit essential information.

**Acceptance checks:** For each meaningful image, document its content role (informative, functional, text image, complex, or decorative) and verify the alternative conveys its purpose in context; no filenames, keyword stuffing or redundant prose.

### 3. Decorative versus functional images — retain, qualify

**Source:** printed pp. 155–157; PDF physical pp. 174–176. The chapter recommends null alt for purely decorative images and destination-oriented alternatives for linked images. It also allows a linked image to have empty alt when an adjacent text link already supplies the same purpose.

**Assessment:** The distinction remains correct. Decorative images should be ignored by assistive technology (commonly `alt=""` in HTML). Functional images need an accessible name describing the action or destination, not a visual inventory of the image. If the same link purpose is already supplied in the same link, avoid duplicated announcements while ensuring the link still has a name. The chapter's “every image must include an alt attribute” statement is a useful authoring rule for HTML content images, but it should not be mistaken for a rule that every image needs non-empty descriptive text. CSS background images are not an alternative mechanism for meaningful content.

**Acceptance checks:** Decorative assets are absent from the accessibility tree; informative images have context-appropriate alternatives; image-only links expose a meaningful accessible name; combined image-and-text links do not announce redundant names.

### 4. Complex images and long descriptions — retain, modernize

**Source:** printed p. 158; PDF physical p. 177. The pancreas diagram example separates a short image identification from a longer explanation of the anatomy and describes the historical `longdesc` debate.

**Assessment:** The need for an equivalent extended explanation remains valid; the specific 2014 discussion of `longdesc` is historical. Do not adopt `longdesc` as a default modern pattern. Provide a concise alternative that identifies the image and make the detailed information available in adjacent structured text, a clearly associated description, or a descriptive page/section linked from the image. For charts, include the data and relationships needed to understand the conclusion, not merely a list of visual objects. SC 1.1.1 is the normative criterion; implementation techniques are not themselves WCAG requirements.

**Acceptance checks:** A screen-reader user can discover the longer explanation from the image context; the explanation communicates the chart/diagram's key data, relationships and conclusion; the same information is available without visual inspection; reading order is coherent.

### 5. Captions, audio description and transcripts — retain, correct terminology

**Source:** printed pp. 157–163; PDF physical pp. 176–182. The chapter distinguishes captions from translation subtitles, describes audio/video description, and recommends transcripts or text alternatives near the media controls. It explicitly says a transcript is useful in addition to, not instead of, captions.

**Assessment:** The distinctions are important, but use the current WCAG definition: captions are synchronized text alternatives for speech and meaningful non-speech audio (including sound effects, music, laughter and speaker identity/location), not simply dialogue subtitles. WCAG 2.2 SC 1.2.2 requires captions for prerecorded synchronized media (Level A); SC 1.2.4 covers live synchronized media (Level AA). SC 1.2.3 (Level A) allows an audio description or a media alternative for prerecorded synchronized media; SC 1.2.5 requires audio description for prerecorded video at Level AA. A transcript is a valuable separate access format and can satisfy certain media-alternative provisions in applicable cases, but a transcript does not automatically replace the synchronized captions required by SC 1.2.2. Audio description conveys important visual information not already available in the soundtrack; if the main audio already conveys all relevant visual information, a separate description may not be necessary.

**Acceptance checks:** Captions are synchronized and cover speech plus meaningful non-speech audio; transcript is discoverable near the player; important visual actions/text not conveyed in audio are described or otherwise made available in an equivalent media alternative; verify the specific SC and exception rather than assuming “transcript present” means all media criteria pass.

### 6. Caption quality and automatic speech recognition — retain

**Source:** printed pp. 160–162; PDF physical pp. 179–181. The chapter describes transcripts as a starting point, time-coding, ASR drafts, line breaks, sound cues and speaker identification.

**Assessment:** The workflow remains useful, but its named tools and examples are dated. Automatic speech recognition is a drafting aid, not evidence of accuracy. Human review is especially important for names, technical vocabulary, accents, multilingual speech, overlapping speakers, timing, punctuation and meaning-bearing non-speech audio. WCAG 2.2 sets outcome requirements rather than mandating a particular production workflow. Captions should not obscure meaningful visual information; legibility and synchronization are quality concerns that should be tested in the actual player and viewport.

**Acceptance checks:** Compare captions against the complete audio; spot-check start/end timing and reading pace; verify speaker changes and relevant sound cues; inspect on mobile and desktop for clipping/overlap; correct ASR errors before release.

### 7. Dynamic media, autoplay and sign language — qualify

**Source:** printed pp. 164–166; PDF physical pp. 183–185. The chapter discourages flashing, unsolicited playback and automatic refresh, and identifies sign-language interpretation as a Level AAA option.

**Assessment:** The risk-reduction direction is sound, but “never autoplay” is broader than WCAG's specific requirements. SC 1.4.2 (Level A) requires a pause/stop or independent volume mechanism when audio plays automatically for more than three seconds. SC 2.2.2 (Level A) requires a pause/stop/hide mechanism for specified automatically moving, blinking or scrolling content lasting more than five seconds alongside other content, and for specified auto-updating content. SC 2.3.1 (Level A) limits flashing to no more than three flashes per second unless below the defined thresholds. WCAG 2.2 SC 1.2.6 Sign Language (Prerecorded) is Level AAA, not AA; it is not a blanket Level A/AA requirement for every prerecorded video. Sign language is a full language, not a word-for-word visual rendering, and localization must use the appropriate language community.

**Acceptance checks:** No content exceeds SC 2.3.1 thresholds; required motion/auto-update controls are available and operable; automatically playing audio over three seconds has the required control; sign-language interpretation is considered for high-stakes or audience-specific content without misrepresenting AAA as AA.

## Current WCAG 2.2 mapping

| Criterion | Level | Relevance to this chapter |
|---|---:|---|
| 1.1.1 Non-text Content | A | Equivalent text alternatives for meaningful non-text content; context and exceptions matter |
| 1.3.3 Sensory Characteristics | A | Instructions cannot rely solely on sensory characteristics |
| 1.4.1 Use of Color | A | Color is not the sole visual means of conveying information/action |
| 1.4.2 Audio Control | A | Control for automatically playing audio over three seconds |
| 1.2.1 Audio-only and Video-only (Prerecorded) | A | Equivalent alternatives for prerecorded audio-only/video-only content |
| 1.2.2 Captions (Prerecorded) | A | Captions for prerecorded audio in synchronized media |
| 1.2.3 Audio Description or Media Alternative (Prerecorded) | A | Audio description or media alternative for prerecorded synchronized media |
| 1.2.4 Captions (Live) | AA | Captions for live synchronized audio |
| 1.2.5 Audio Description (Prerecorded) | AA | Audio description for prerecorded synchronized video |
| 1.2.6 Sign Language (Prerecorded) | AAA | Sign-language interpretation for prerecorded synchronized audio |
| 2.2.2 Pause, Stop, Hide | A | Controls for specified moving/blinking/scrolling and auto-updating content |
| 2.3.1 Three Flashes or Below Threshold | A | Flashing threshold |

The table is a selected mapping, not a complete WCAG audit checklist. The normative Recommendation is the conformance source; WAI “Understanding” pages explain intent and techniques but are informative. WCAG level labels must remain explicit. The book's 2014 WCAG 2.0 mapping is historical and should not be copied into a current project specification without rechecking the current criterion text and level.

## Evidence and limitations

- Reviewed the supplied extracted source text for printed pp. 151–166 (PDF physical pp. 170–185) and used the existing chapter locator/opener verification for the printed-page mapping. The synthesis's full chapter coverage notes printed pp. 151–170 (physical pp. 170–189); the claim-level selection here focuses on the media-design material through presentations.
- Current normative cross-check: W3C *Web Content Accessibility Guidelines (WCAG) 2.2*, Recommendation, including SC 1.1.1, 1.2.1–1.2.6, 1.3.3, 1.4.1–1.4.2, 2.2.2 and 2.3.1. The official WAI Understanding pages were used for interpretation, not as substitutes for the normative criteria.
- No product code, actual media file, caption track, screen reader, player, keyboard workflow, flash-analysis tool or representative user was tested. Acceptance checks above are proposed verification criteria, not test results.
- No complete figure/diagram audit was performed. The historical platform/tool references and demographic claims in the book were not treated as current facts.
- Assistant-assisted review is not owner/editor acceptance. Keep manifest `claim_review`, `reviewer` and `reviewed_on` states unchanged (`not_started`) until the owner performs the defined human review.

## Primary references

- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) — normative Recommendation.
- W3C WAI, [Understanding SC 1.2.2 Captions (Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded) — informative explanation of caption scope and meaningful non-speech audio.
- W3C WAI, [Understanding SC 1.2.3 Audio Description or Media Alternative (Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/audio-description-or-media-alternative-prerecorded) — informative explanation of audio-description purpose and alternatives.
