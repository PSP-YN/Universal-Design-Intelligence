# Form Design and Validation — Field Guide

**Type:** Applied cross-source synthesis  
**Scope:** Data entry, onboarding, applications, checkout, settings and multi-step workflows  
**Evidence boundary:** This guide combines interaction, content, accessibility and frontend notes. Legal, financial, medical or regulated forms require domain-specific review beyond this guide.

## 1. Treat a form as a task

A form is not a collection of fields. It is a conversation in which the system asks for information, explains why it is needed, checks it, and helps the user recover from mistakes.

Before designing:
- identify the user goal and the minimum information required;
- explain why sensitive or unexpected data is requested;
- distinguish required from optional fields;
- determine dependencies and conditional questions;
- identify the authoritative validation rules;
- decide what happens to entered data after errors, navigation or interruption;
- define privacy, retention and security constraints.

Do not collect data “just in case”. Every field adds effort, error risk and responsibility.

## 2. Field anatomy

A well-formed field usually has:
- a persistent visible label;
- an appropriate native control;
- concise instructions only when needed;
- constraints communicated before submission;
- an error message associated with the field when invalid;
- an accessible name and programmatic relationships.

Placeholder text is not a replacement for a label. Example values should be clearly distinguished from instructions. Use the input type and autocomplete semantics that match the task.

## 3. Ask in the user's language

- Use familiar words and concrete questions.
- Ask one coherent thing per field.
- Explain unfamiliar terms at the point of use.
- State units and accepted formats.
- Show examples only when they reduce ambiguity.
- Do not use internal database names or implementation language.
- Localize labels, help, errors, dates, numbers and validation messages together.

For multilingual experiences, test actual scripts and input methods. Do not assume translated text has the same length or that a keyboard/input method behaves identically across devices.

## 4. Sequence and grouping

Order fields by the user's mental model and task flow, not by database schema. Group genuinely related questions and give groups meaningful headings. Ask conditional questions only when the condition applies. If a workflow is long, consider progressive disclosure or multiple steps—but show progress, preserve entered data and make navigation predictable.

A multi-step form is not automatically easier. It can hide total effort and make review harder. Use it when the task has meaningful stages or dependencies, and test whether people understand the sequence.

## 5. Validation and error recovery

- Validate constraints close to the point where they matter.
- Avoid showing errors before the user has had a reasonable opportunity to answer.
- On submission, provide a concise error summary when multiple fields fail.
- Associate each field error with its control and expose invalid state programmatically.
- Explain how to fix the problem, not merely that it is wrong.
- Preserve valid entered values after failure.
- Move focus predictably to the summary or first invalid field without disorienting users.
- Avoid duplicate or contradictory inline and summary messages.
- Do not rely only on red, icons or screen position.

Distinguish client-side convenience checks from authoritative server-side validation. The server must validate untrusted input. Never imply that client validation guarantees acceptance or security.

## 6. Sensitive and high-impact data

For sensitive fields:
- state the purpose and whether the field is required;
- minimize collection and retention;
- avoid exposing values unnecessarily;
- use appropriate input modes and masking carefully;
- do not reveal whether an account or identity exists where that would create a security risk;
- provide a review step before consequential submission;
- clearly state whether submission is final, reversible or still pending.

Never imply that an action has been submitted, approved or saved until the system confirms that outcome. For OTP, CAPTCHA, identity verification or payment, clearly communicate what the user must do and what the system can actually verify.

## 7. Submission states

| State | Required communication |
|---|---|
| Ready | What is required and what happens on submit |
| Submitting | Prevent accidental duplicate submission; indicate progress |
| Success | Confirm the action actually completed and explain next step |
| Validation failure | Identify fields and explain correction |
| Server failure | Say the request did not complete if known; preserve entered data |
| Offline/timeout | Distinguish unknown outcome from confirmed failure; provide safe retry guidance |
| Duplicate/conflict | Explain the conflict and how to resolve it |

A timeout does not always mean the server did nothing. For consequential operations, design idempotency and status reconciliation into the system rather than encouraging blind repeated submission.

## 8. Accessibility and input behavior

- Use semantic form controls and explicit labels.
- Group related controls with fieldset/legend where appropriate.
- Ensure every function is keyboard operable.
- Keep focus visible and logical.
- Provide adequate target size and spacing.
- Support browser autofill and password managers when appropriate.
- Do not block paste into authentication or recovery fields without a compelling, tested reason.
- Make error summary links move focus to the relevant control.
- Ensure zoom, text resizing and narrow viewports do not obscure fields or actions.
- Test with keyboard and assistive technology; automated checks alone are insufficient.

## 9. Review checklist

- [ ] Every field supports a stated user or compliance need.
- [ ] Required/optional status and purpose are clear.
- [ ] Labels persist when users type.
- [ ] Format, units and constraints are understandable before failure.
- [ ] Field order follows the user's task.
- [ ] Conditional logic is predictable.
- [ ] Errors are actionable, associated and announced.
- [ ] Valid input survives validation and server failures.
- [ ] Duplicate submission and uncertain outcomes are handled safely.
- [ ] Keyboard, zoom, autofill and assistive-technology behavior are tested.
- [ ] Sensitive data collection and retention have been reviewed.

## 10. Source trail

- [Interaction states, feedback and recovery](../research/notes/INTERACTION-STATE-AND-RECOVERY-PATTERNS.md)
- [Interaction chapter notes](../research/notes/INTERACTION-CHAPTER-NOTES.md)
- [Accessibility and frontend engineering](../research/notes/ACCESSIBILITY-AND-FRONTEND-ENGINEERING-NOTES.md)
- [Research and content notes](../research/notes/RESEARCH-AND-CONTENT-CHAPTER-NOTES.md)
- [Current frontend standards cross-check](../research/notes/CURRENT-FRONTEND-STANDARDS-CROSSCHECK.md)
- [Editorial quality standard](EDITORIAL-QUALITY-STANDARD.md)

This is a design and implementation guide, not a substitute for security, privacy, legal or domain-specific validation.
