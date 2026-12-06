# Accessibility and Device Validation Protocol

This protocol applies to the UDI knowledge library's actual reading and retrieval surfaces: GitHub's rendered Markdown, local Markdown viewers/editors, and the command-line retrieval workflow. It does not treat optional UI starter code as the product being validated.

## Surfaces and checks

| Surface | Required checks | Evidence |
|---|---|---|
| GitHub web reading view | Heading outline, link names, table readability, code-block reading, keyboard-only navigation, browser zoom/reflow | Browser/version, viewport, screenshots, observed blockers |
| Desktop local reading | Markdown rendering, search output, copy/paste of citations and commands, keyboard navigation | OS, viewer, terminal, command logs |
| Phone reading | Repository navigation, table wrapping, code-block horizontal scroll, link target size, zoom/reflow | Device/browser, viewport, screenshots |
| Screen reader | Heading navigation, link purpose, table headers, list structure, code block announcement, focus order | Screen reader/version, browser, task results |
| Reduced motion / contrast | Ensure documentation does not depend on motion or color-only meaning; inspect optional visual assets | Settings, affected asset/path |

## Minimum assistive-technology matrix

- Linux: Orca with Firefox or Chromium.
- Android: TalkBack with Chrome.
- Windows (if available): NVDA with Firefox or Chrome.
- iOS/macOS (if available): VoiceOver with Safari.

Not every platform must be owned by the maintainer, but unsupported combinations must remain explicitly untested. Automated linting cannot prove screen-reader usability.

## Device coverage

At minimum, test one desktop browser and one phone browser at narrow portrait width. Include 200% zoom on desktop. Record exact device/browser versions. A screenshot alone cannot establish keyboard or assistive-technology behavior.

## Result

No physical-device or assistive-technology session is claimed by this document. Record results in `OWNER-ACCEPTANCE-TEST.md` or attach a dated session report before claiming this validation complete.
