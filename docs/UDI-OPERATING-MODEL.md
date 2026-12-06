# UDI Operating Model

> The [Product Charter and Architecture](PRODUCT-CHARTER-AND-ARCHITECTURE.md) is the source of truth for UDI scope, workflows and boundaries. This document supplies the shared execution and quality model.

## 1. One system, multiple production disciplines
UDI has a shared core and specialized workflows. The shared core covers audience research, intent, information architecture, creative direction, accessibility/inclusion, production quality, distribution and measurement. Each discipline adds its own craft standards and tools.

## 2. Intake contract
Before production, collect or infer:
- Output type and platform
- Audience, context, language and accessibility needs
- User problem or viewer promise
- Primary action / desired outcome
- Required features, content, assets and integrations
- Constraints: time, budget, device, stack, hosting, policies
- Competitors and references, if relevant
- Success metrics and acceptance criteria

If a critical requirement is unknown, ask one focused question. Otherwise state assumptions and proceed with reversible choices.

## 3. Scope profiles
### Academic / learning
Prefer explainable architecture, clear content, simple implementation and demonstrable behavior. Avoid overengineering.
### Hackathon / demo
Optimize first-use clarity, a reliable end-to-end demo, credible claims, judge comprehension and resilience to poor connectivity.
### Startup / product
Optimize value proposition, trust, onboarding, activation, conversion, retention, support and measurable acquisition.
### Enterprise
Optimize consistency, governance, accessibility, security, auditability, localization, role complexity, integration and maintainability.
### Media / creator
Optimize audience promise, narrative, hook, pacing, legibility, sound, captions, platform fit, originality and retention without misleading packaging.

## 4. Standard workflow
1. Discover: clarify audience, problem, desired outcome and constraints.
2. Research: inspect primary standards, competitor patterns and user evidence.
3. Define: write requirements, journeys, content architecture and acceptance criteria.
4. Direct: choose a coherent visual/verbal direction and record rationale.
5. Design: tokens, layouts, components, states, storyboards or scripts.
6. Produce: implement or create assets.
7. Verify: test actual output on target platforms and devices.
8. Improve: prioritize defects by severity and evidence.
9. Release: accessibility, privacy, security, metadata, analytics and rollback.
10. Learn: gather feedback and update the evidence ledger.

## 5. Decision hierarchy
1. User safety, privacy, legal and platform policy
2. Correctness and core task completion
3. Accessibility and comprehension
4. Performance and reliability
5. Brand coherence and visual quality
6. Acquisition and conversion
7. Novelty and decoration

A lower-ranked objective must not undermine a higher-ranked one.

## 6. Evidence labels
- STANDARD: normative specification or testable requirement
- OFFICIAL GUIDANCE: official platform/vendor recommendation
- RESEARCH: published empirical study
- PRACTICE: established practitioner technique
- HYPOTHESIS: unvalidated assumption to test
- PROJECT DECISION: chosen trade-off for a particular project

Every non-obvious rule should include source, edition/date, page/section, applicability, confidence and a validation method.

## 7. Improvement loop
Observe -> identify friction -> form a hypothesis -> change one meaningful variable -> test -> compare -> retain, revert or investigate. Do not optimize from aesthetics alone. Use task success, error rate, time-on-task, accessibility, performance and business metrics as appropriate.

## 8. Definition of done
A deliverable is done only when its acceptance criteria are met, critical interactions work, target formats render correctly, quality checks are recorded, limitations are disclosed and handoff instructions exist.
