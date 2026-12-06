# UDI Motion Starter

A reusable Remotion composition kit for short-form product stories, explainers, launch videos and product walkthroughs. It includes title reveals, lower thirds, quote cards and data/stat reveals, with landscape and vertical compositions.

## Requirements

- Node.js 20 or newer recommended
- pnpm 9 or newer
- FFmpeg available for rendering

## Install and run

```bash
cd templates/video/remotion-starter
pnpm install
pnpm dev
```

Remotion Studio opens locally. Select `UDI-Landscape-Showcase` or `UDI-Vertical-Showcase` to preview the compositions.

## Render

```bash
pnpm render:vertical
pnpm render:landscape
```

Rendered files are written to `out/` (ignored by Git). To render a custom composition:

```bash
pnpm exec remotion render src/index.ts UDI-Vertical-Showcase out/custom.mp4
```

## UDI library intro reel

The vertical composition is a 30-second, 1080×1920 silent introduction to the personal knowledge library. It uses original typography and vector shapes only; no stock footage, external music or unlicensed media. Corpus figures come from the local source audit. It explicitly states that a locator is not a chapter review. Text is embedded in each scene as captions. Review the full render on a phone before publishing.

## Reusable components

- `AnimatedTitle` — spring-based title, kicker and subtitle reveal.
- `LowerThird` — speaker identity strip.
- `StatReveal` — animated metric with an optional source line.
- `QuoteCard` — readable quotation and attribution card.
- `theme.ts` — color, typography, spacing and motion tokens.

## Editing rules

1. Replace all sample names, quotes and numbers. The sample `3×` metric is illustrative, not evidence.
2. Provide a source for every metric and verify that the source supports the exact claim.
3. Keep titles concise and within the composition's safe area.
4. Avoid motion that delays comprehension; prefer short entrances and stable reading holds.
5. Review captions, contrast, audio, crop and actual platform overlays using the parent `templates/video` checklists.
6. Keep licensed fonts, footage, music and logos documented. This starter contains no third-party media assets.

## Remotion license

Remotion is not MIT-licensed. Its official licensing page currently describes a Free License for individuals and companies of up to three people, including unlimited commercial use, subject to its terms. Larger/ineligible entities need a Company License. Check the current [Remotion licensing page](https://www.remotion.dev/pricing) and [license text](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md) before using it for an organization or product. UDI does not bundle or sublicense Remotion.

## Scope

This is a starter composition set, not a full non-linear editor, automated caption transcriber, rights manager or guarantee of platform acceptance. Render output and verify it on the target device before publishing.
