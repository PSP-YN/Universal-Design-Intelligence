# Accessibility and Device Validation Protocol

This protocol is an optional reading-surface quality audit for UDI's Markdown and retrieval materials (GitHub's rendered Markdown, local Markdown viewers/editors, and the command-line retrieval workflow). It is not a prerequisite for completing, maintaining or using the knowledge library. Optional UI starter code is not the product being validated.

## Surfaces and checks

| Surface | Required checks | Evidence |
|---|---|---|
| GitHub web reading view | Heading outline, link names, table readability, code-block reading, keyboard-only navigation, browser zoom/reflow | Browser/version, viewport, screenshots, observed blockers |
| Desktop local reading | Markdown rendering, search output, copy/paste of citations and commands, keyboard navigation | OS, viewer, terminal, command logs |
| Phone reading (optional cross-device audit) | Repository navigation, table wrapping, code-block horizontal scroll, link target size, zoom/reflow | Device/browser, viewport, screenshots |
| Screen reader | Heading navigation, link purpose, table headers, list structure, code block announcement, focus order | Screen reader/version, browser, task results |
| Reduced motion / contrast | Ensure documentation does not depend on motion or color-only meaning; inspect optional visual assets | Settings, affected asset/path |

## Minimum assistive-technology matrix

- Linux: Orca with Firefox or Chromium.
- Android: TalkBack with Chrome.
- Windows (if available): NVDA with Firefox or Chrome.
- iOS/macOS (if available): VoiceOver with Safari.

Not every platform must be owned by the maintainer, but unsupported combinations must remain explicitly untested. Automated linting cannot prove screen-reader usability.

## Validation tiers

- **Library baseline:** automated link/corpus checks plus owner review of the README, topic index, selected Markdown guides and local search/retrieval on the owner's normal workstation. A phone is not required.
- **Optional cross-device audit:** test a phone browser at narrow portrait width if mobile reading is an intended use case. Include 200% zoom on desktop and record exact browser/device versions.
- **Optional assistive-technology audit:** run the screen-reader matrix when making an accessibility-compatibility claim about a specific reading surface. Do not infer compatibility from semantic Markdown or automated checks alone.

A screenshot alone cannot establish keyboard or assistive-technology behavior.

## Result

No physical-device or assistive-technology session is claimed by this document. These optional audits remain untested; that does not block the core Markdown knowledge library. Record results in `OWNER-ACCEPTANCE-TEST.md` or attach a dated session report before claiming a particular cross-device or assistive-technology audit complete.
