# Interface Patterns and Prototyping — Selected Chapter Notes

Scope: selected evidence from *Designing User Interfaces*, first edition (Dario Calonaci, 2021). PDF locators are extracted page indices. These notes preserve useful principles without treating a pattern catalogue or tool walkthrough as a universal prescription.

## Patterns are reusable hypotheses, not mandatory answers

**Source:** pattern-design discussion — PDF locator 311.

The source cautions that not all problems are equal and therefore not all patterns fit every context. It recommends maintaining an accessible internal/team pattern library that can be adapted for different styles and languages and updated as the medium changes.

**Application:** a design-system pattern should record the user problem, when to use it and when not to, interaction states, responsive behavior, content constraints, accessibility requirements, evidence, known limitations, version and migration notes. Do not copy a familiar pattern merely because it is common. Compare task, risk, frequency, environment and mental model first.

## Prototype the uncertain interaction, not the entire product

**Source:** prototyping section — PDF locator 444.

The source demonstrates using Figma frames and variants to explore a small swipe interaction by duplicating a base state and defining alternate states. The durable lesson is to represent interaction states and transitions explicitly before committing to implementation.

**Application:**
- Identify the riskiest interaction assumption.
- Prototype the smallest flow that exposes that assumption.
- Model default, hover/focus, pressed, disabled, loading, success and error states where relevant.
- Include realistic content, long labels and narrow layouts.
- Test the prototype with representative users or stakeholders.
- Record what the prototype cannot validate, such as performance, real data behavior, accessibility-tree semantics or backend failures.

A clickable prototype is not proof that the implemented product works. It is a low-cost way to inspect and test a hypothesis.

## Component-library governance

- Prefer semantic variants over one-off overrides.
- Keep tokens and component APIs consistent.
- Avoid creating a new component for every visual variation.
- Make exceptions explicit and document their rationale.
- Retire patterns when evidence or platform behavior changes.

## Source limitations

The Figma workflow reflects the book's publication period. Do not assume menu names or prototype capabilities match current Figma. Verify current tool behavior separately. Pattern examples are inspiration and evidence leads, not substitutes for usability testing, platform guidance or accessibility validation.
