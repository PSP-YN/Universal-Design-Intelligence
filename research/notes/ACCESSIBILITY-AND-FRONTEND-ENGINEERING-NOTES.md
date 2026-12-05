# Accessibility and Frontend Engineering — Evidence Notes

Review status: targeted retrieval from the private corpus. PDF locators are extracted page indices; EPUB locators are spine-section identifiers, not page numbers. These are selected notes, not exhaustive source reviews.

## A Web for Everyone — Sarah Horton and Whitney Quesenbery
- PDF locator 141: headings and labels should describe topic or purpose.
- PDF locator 249: keyboard focus must be movable to and from operable page components.
- PDF locator 119: semantic structure exposes headings and navigation opportunities to assistive technology.
- PDF locator 255: headings and labels support users through tasks.
- Derived practice: use semantic landmarks and heading order; label controls by purpose; expose visible keyboard focus; provide keyboard operation for all critical flows.
- Validation: inspect heading outline and accessible names; complete primary tasks using keyboard only; verify focus order, visibility and return paths.

## Inclusive Design for a Digital World — Regine M. Gilbert
- PDF locator 34: inclusive design must account for geography, infrastructure, language and culture in addition to disability.
- PDF locator 48: disability types and common inclusive features are discussed as a design consideration.
- PDF locator 196: inclusive design is framed as changing product design assumptions rather than attaching accessibility as a late-stage fix.
- Derived practice: identify exclusion caused by context, device, connectivity, language and ability; provide equivalent ways to complete essential tasks; involve affected users in research.
- Validation: test with different input methods, language/content lengths, device constraints and assistive technologies. Avoid claiming that one persona represents a whole disability group.

## CSS: The Definitive Guide
- PDF locator 653: Flexbox is presented as a layout system for flexible one-dimensional arrangements.
- PDF locator 771: Grid and Flexbox have related but distinct layout behaviors.
- PDF locators 1495 and 1501: container queries and feature support are discussed.
- Derived practice: choose layout primitives based on relationships—Flexbox for directional distribution, Grid for two-dimensional structure—and use progressive enhancement where support varies.
- Caveat: this is a technical reference whose edition may predate current CSS capabilities. Verify modern syntax and support against current MDN and browser documentation before implementation.

## Web Performance in Action
- PDF locator 56: the stated goal is reducing browser time spent loading and rendering.
- PDF locator 103: prioritizing above-the-fold rendering is discussed as a perceived-performance technique.
- PDF locator 218: script loading behavior can interfere with rendering.
- PDF locator 262: caching and network request interception are discussed as performance mechanisms.
- Derived practice: prioritize critical content, avoid blocking rendering unnecessarily, optimize image/font delivery and measure network/rendering behavior under realistic conditions.
- Caveat: performance techniques and metrics evolve. Verify current Core Web Vitals and browser behavior against current primary documentation.

## Learning React
- PDF locator 221: rendering is described as responding to changes in props and state.
- PDF locator 225: component state ownership and updates are discussed.
- PDF locator 335: error boundaries/fallback rendering appear in the source material.
- Derived practice: keep state ownership deliberate, make component inputs explicit, avoid unnecessary state duplication and design clear failure boundaries.
- Caveat: the book's version may not cover current React APIs or framework conventions. Check current React documentation before adopting patterns.

## HTML & CSS QuickStart Guide
- EPUB locator `Paragraphs | OEBPS/text00011.html`: semantic elements contribute to understandable and maintainable document structure.
- EPUB locator `Forms Overview | OEBPS/text00018.html`: forms and input elements provide user input.
- EPUB locator `HTML and CSS Basic Structure | OEBPS/text00006.html`: HTML elements form the document structure.
- Derived practice: use HTML elements according to meaning, associate labels and instructions with form controls, and use CSS to style semantic structure rather than replacing it with generic containers.
- Caveat: introductory source; modern semantic HTML, accessibility and browser behavior require current standards checks.

## Cross-source application
- Accessibility is an architectural property of content structure, interaction and input support.
- Use current standards and browser documentation for implementation details.
- A semantic DOM or automated audit alone does not prove that a real user can complete a workflow.
