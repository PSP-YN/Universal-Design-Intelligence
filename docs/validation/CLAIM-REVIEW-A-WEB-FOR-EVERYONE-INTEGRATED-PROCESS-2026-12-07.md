# Claim review — A Web for Everyone, Chapter 11: In Practice: An Integrated Process (2026-12-07)

**Review type:** assistant-assisted, selected-claim source comparison and current W3C guidance cross-check.  
**Source:** Sarah Horton and Whitney Quesenbery, *A Web for Everyone: Designing Accessible User Experiences* (2014), supplied PDF.  
**Source locator:** Chapter 11 opener, PDF physical p. 210; reviewed chapter content PDF physical pp. 212–224 (printed pp. 193–205), within the chapter range physical pp. 210–226 (printed pp. 192–207 on the numbered pages following the opener). Chapter opener is recorded as image-checked in the chapter locator register.  
**Review boundary:** seven selected claim areas, not a line-by-line audit of every paragraph, figure, historical product example or referenced study.

## Decision summary

| # | Claim area | Decision | Current standards / qualification |
|---|---|---|---|
| 1 | Accessibility must be embedded in organizational culture and shared delivery accountability | Retain, operationalize | WAI lifecycle guidance supports ownership, resources, monitoring and continuous improvement; this is governance guidance, not a WCAG conformance criterion |
| 2 | Begin with an honest assessment of the product, team, process, capability and resources | Retain | Scope and baseline must cover product surfaces, workflows, content, technology, staff skills, authority, release cadence and remediation capacity |
| 3 | Policies, role-specific training and accountable decision rights sustain the practice | Retain, qualify | Policies and training are governance controls, not proof of accessible outcomes; legal requirements vary by jurisdiction and sector |
| 4 | Authoring and development tools should support accessible creation and be usable by disabled authors | Retain, modernize | ATAG 2.0 Part A covers authoring-tool UI accessibility; Part B supports accessible content production; it is a distinct standard from WCAG for end-user content |
| 5 | Shared style guides, templates and media libraries reduce drift and repeated defects | Retain, qualify | Reuse can propagate errors as well as good patterns; assets and guidance need ownership, versioning, review and contextual alternatives |
| 6 | Procurement is a leverage point for accessibility | Retain, strengthen | Evaluate evidence and workflows before purchase; contract requirements, applicable standards, exceptions, remediation and release updates must be explicit; no single legal rule applies everywhere |
| 7 | Disabled people, expert manual review and automated tools must all contribute to evaluation and maintenance | Retain, strengthen | WCAG-EM 2.0 (2026) gives a structured evaluation method; tools cannot determine all accessibility aspects; conformance and user evaluation are complementary |

## Claim-level findings

### 1. Accessibility as organizational practice and shared accountability — retain, operationalize

**Source:** printed pp. 193–195; PDF physical pp. 212–214. The chapter rejects accessibility as a final specialist hand-off. It calls for management commitment, team-wide responsibility and authority, routine QA checks and inclusive user research. It also warns against treating accessibility specialists as an external policing function.

**Assessment:** The core is supported by current W3C WAI guidance. Its Planning and Managing Web Accessibility resource organizes work into initiate, plan, implement and sustain activities, repeated over time. It recommends objectives, stakeholder support, policy, assigned responsibilities, budget, training, early/regular evaluation, progress tracking and monitoring. This is an informative organizational framework, not a normative WCAG standard or a guarantee of conformance. Shared responsibility must not mean responsibility is vague: name an accountable owner, decision rights, delivery roles, escalation path and release authority. Specialist expertise remains valuable; integrate it into decisions rather than replacing it with diffuse collective ownership.

**Acceptance checks:** Name an accountable accessibility owner and executive sponsor; define design/content/engineering/QA/procurement responsibilities; give teams authority to raise and block release-critical issues; track defects to verified resolution; review goals and capability at planned intervals.

### 2. Baseline assessment and resource planning — retain

**Source:** printed pp. 195–198; PDF physical pp. 214–217. The chapter's checklist assesses current site semantics and interactions, media, CMS/platform, team size and structure, management support, decision authority, development/release processes, bug tracking, attitudes, knowledge and skills.

**Assessment:** This is a sound change-management method. A useful baseline must be more than a single automated scan or a one-time WCAG score. Inventory representative product templates, states, key tasks, content types, embedded/third-party components, authoring workflows, devices and assistive-technology dependencies. Record the evaluation scope, target conformance level, methods, known barriers, risk, owner, remediation effort and residual limitations. Assess internal capability and the resources needed to maintain improvements, not just initial remediation.

**Acceptance checks:** Produce a scoped baseline covering representative pages/views and complete workflows; include content, interaction, media and third-party surfaces; record technical and usability findings separately; identify owners, severity, effort and target dates; establish a funded remediation and maintenance plan.

### 3. Policies, training and decision rights — retain, qualify

**Source:** printed pp. 198–199; PDF physical pp. 217–218. The chapter recommends documenting organizational commitment and providing awareness for everyone, core web-accessibility knowledge for the product team and role-specific tool/skill training.

**Assessment:** WAI recommends an approved policy that identifies goals, scope, target standard and timing, responsibilities, content processes, QA, infrastructure and reporting. It also recommends training tailored to management, design, development, testing and content roles. These practices improve organizational readiness but do not demonstrate that a product meets WCAG. Policies must identify who funds work, approves exceptions, owns vendor follow-up and decides release readiness. Public accessibility statements should accurately describe scope, known barriers and contact/feedback routes; they are not substitutes for internal controls or independent evaluation. Avoid implying one universal legal requirement: applicable law and procurement duties depend on jurisdiction, sector, product and organization.

**Acceptance checks:** Maintain a dated, approved policy with scope, target standard/level, responsibilities, milestones and exception process; define role-specific training and refresh cadence; assess competency through practical work; keep public statements consistent with evidence and known limitations.

### 4. Authoring/development tools — retain, modernize

**Source:** printed pp. 199–200; PDF physical pp. 218–219. The chapter argues that CMS, design and development tools can either enable or obstruct accessible authoring. It highlights templates, semantic markup, text alternatives, captions, validation and usable authoring interfaces.

**Assessment:** ATAG 2.0 is the relevant W3C Recommendation for authoring tools. Part A addresses accessibility of the tool UI for authors with disabilities; Part B addresses how the tool enables, supports and promotes creation of accessible content. This distinction matters: a CMS can emit content that conforms to WCAG while its editing UI remains inaccessible, or have an accessible UI while enabling authors to publish inaccessible output. ATAG 2.0's normative references are WCAG 2.0-era; WAI's current overview encourages use of the latest WCAG 2 version for content. Do not misrepresent ATAG as an updated WCAG 2.2 standard.

**Acceptance checks:** Evaluate the authoring interface with keyboard and assistive technologies; verify authoring workflows for alternatives, captions, headings, language, structure and accessible templates; check generated output against current WCAG; test role-based editing and review; assess whether automated checking and repair features are understandable and actionable.

### 5. Style guides, reusable templates and media libraries — retain, qualify

**Source:** printed pp. 200–202; PDF physical pp. 219–221. The chapter recommends documenting design/content/code conventions, terminology, examples and the research behind decisions. It also proposes centrally managed media, alt text, scripts and transcripts to avoid repeated work.

**Assessment:** Shared systems can improve consistency and reduce regressions, but reuse is not inherently safe. Incorrect alternative text, stale captions, inaccessible templates or outdated guidance can propagate across many pages. Alternatives must be appropriate to each use: identical image assets may be decorative in one context and informative or functional in another. Treat guidance and assets as maintained product infrastructure: assign owners, version changes, record provenance and intended use, review after source changes and provide a correction path. Do not treat a central asset library as permission to reuse context-specific descriptions blindly.

**Acceptance checks:** Version and assign owners to design/content/accessibility guidance; test shared components and templates against current criteria; store media alternatives with context and provenance; review captions/transcripts after media edits; provide a deprecation and migration process for unsafe patterns.

### 6. Procurement as accessibility leverage — retain, strengthen

**Source:** printed pp. 201–202; PDF physical pp. 220–221. The chapter notes that organizations buy many tools they do not build and that inaccessible collaboration, CMS and workplace tools can exclude disabled employees and undermine accessible content production. It recommends educating purchasing teams and vendors.

**Assessment:** Procurement is a legitimate control point, but a vendor's statement, score or marketing claim is not sufficient evidence. Define accessibility requirements before purchase, identify the applicable standard and version, request a conformance report with scope and known exceptions, evaluate key workflows with disabled users and assistive technologies, and test the product's actual configuration. Contract terms should address remediation timelines, accessibility regressions, product updates, support, documentation and exit/renewal decisions. Legal requirements differ; the book's California and UK examples are historical and jurisdiction-specific, not universal procurement law.

**Acceptance checks:** Include accessibility criteria in RFPs and contracts; request current, scoped evidence and exception details; test high-risk authoring and collaboration workflows before selection; assign vendor issue owners and remediation SLAs; re-evaluate after major vendor updates and at renewal.

### 7. Inclusive evaluation, tools and ongoing maintenance — retain, strengthen

**Source:** printed pp. 202–205; PDF physical pp. 221–224. The chapter recommends including disabled people in research, usability testing, advisory groups and beta testing; combining automated checks, trained manual review and assistive-technology testing; and monitoring content and multimedia during ongoing maintenance.

**Assessment:** The core is strongly supported. W3C's WCAG-EM 2.0 (Group Note, July 2026) provides a technology-agnostic procedure to define scope, explore the product, select a representative sample, evaluate it and report findings. It is a methodology, not a new conformance standard, certification or guarantee that every product state has been tested. W3C also states that many checks are not fully automatable and that tools assist rather than determine accessibility. Evaluation with disabled people reveals usability barriers that conformance evaluation alone may miss; user sessions do not replace WCAG evaluation either. Combine automated checks, skilled manual review, assistive-technology testing and task-based evaluation with a range of disabled participants. Document participant/task scope and avoid generalizing a small formative sample to all disabled people. Keep evaluation in normal release and content-maintenance cycles.

**Acceptance checks:** Define evaluation scope and conformance target; sample representative templates, states and workflows using WCAG-EM 2.0 where appropriate; pair automated findings with manual criteria-by-criteria review; test relevant browser/AT combinations; conduct task-based studies with disabled participants throughout development; log evidence, limitations and remediation; rerun checks after content, code, template and vendor changes.

## Current standards and guidance mapping

| Reference | Status/type | Application and boundary |
|---|---|---|
| WCAG 2.2 | W3C Recommendation | Normative technical success criteria for web content; use the latest WCAG 2 version, but it is not an organizational accessibility-management framework |
| ATAG 2.0 | W3C Recommendation | Authoring-tool UI accessibility (Part A) and support for producing accessible content (Part B); distinct from end-user WCAG conformance |
| WCAG-EM 2.0 | W3C Group Note, July 2026 | Structured evaluation methodology for WCAG 2 conformance; not a new WCAG standard or certification |
| Planning and Managing Web Accessibility | W3C WAI informative guidance | Organizational lifecycle activities: initiate, plan, implement and sustain; not normative success criteria |
| Involving Users in Evaluating Web Accessibility | W3C WAI informative guidance | Disabled-user evaluation complements, but does not replace, WCAG conformance evaluation |
| Accessibility evaluation tools guidance | W3C WAI informative guidance | Tools assist; human judgement remains necessary and automated tools cannot determine all accessibility aspects |

## Evidence and limitations

- Reviewed the supplied PDF text layer for printed pp. 193–205 (PDF physical pp. 212–224), within the chapter context printed pp. 192–209 (physical pp. 211–228); chapter opener at physical p. 210 is recorded as image-checked in the locator register. The reviewed content includes organizational commitment, accessibility statements, site/team assessment, resource and process planning, policies/training, authoring tools, style guides/media libraries, procurement, disabled-user participation, evaluation tools, maintenance and chapter summary.
- Current-source cross-check used W3C WCAG 2.2 overview, ATAG 2.0 and its current WAI overview, WCAG-EM 2.0 (2026), WAI planning/management, policy, implementation, tool-selection and disabled-user evaluation guidance.
- The chapter's BS 8878 and procurement examples reflect the 2014 publication context. No claim is made here about current legal status, legal applicability or procurement obligations in any particular jurisdiction.
- No organization, vendor, authoring tool, product, accessibility statement, contract, automated checker, assistive-technology workflow or disabled-participant study was tested. Acceptance checks are proposed verification criteria, not observed outcomes.
- This is an assistant-assisted selected-claim review, not owner/editor acceptance. Keep manifest `claim_review`, `reviewer` and `reviewed_on` states unchanged (`not_started`) until human review is performed.

## Primary references

- W3C WAI, [Planning and Managing Web Accessibility](https://www.w3.org/WAI/planning-and-managing/) — organizational lifecycle guidance.
- W3C WAI, [Plan: Create an Accessibility Policy](https://www.w3.org/WAI/planning-and-managing/plan/) — policy, responsibilities, resources and monitoring.
- W3C WAI, [Implement](https://www.w3.org/WAI/planning-and-managing/implement/) — role-based skills, delivery integration and progress tracking.
- W3C, [Authoring Tool Accessibility Guidelines (ATAG) 2.0](https://www.w3.org/TR/ATAG20/) — normative authoring-tool standard.
- W3C WAI, [ATAG Overview](https://www.w3.org/WAI/standards-guidelines/atag/) — Part A/Part B distinction and current guidance.
- W3C, [WCAG Evaluation Methodology (WCAG-EM) 2.0](https://www.w3.org/TR/WCAG-EM/) — current July 2026 evaluation methodology.
- W3C WAI, [Selecting Web Accessibility Evaluation Tools](https://www.w3.org/WAI/test-evaluate/tools/selecting/) — automation limits and human judgement.
- W3C WAI, [Involving Users in Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/involving-users/) — user evaluation and conformance are complementary.
- W3C WAI, [WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/) — status of WCAG 2.2 and recommendation to use the latest WCAG 2 version.
