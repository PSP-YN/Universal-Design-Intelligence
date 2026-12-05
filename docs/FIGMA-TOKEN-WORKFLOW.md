# Figma and Tokens Studio token workflow

UDI keeps its canonical design tokens in `packages/tokens/tokens.json`. This file is UDI's internal source format; it is not itself a W3C DTCG document. The exporter creates Design Tokens Community Group (DTCG) Format Module 2025.10 files for Figma handoff.

## What is generated

Run:

```bash
python3 scripts/figma_tokens.py export
python3 scripts/figma_tokens.py check
```

The exporter produces 89 typed tokens across five token sets:

| Token set | File | Purpose |
|---|---|---|
| Core | `packages/tokens/figma-export/core.json` | Primitive/semantic colors, spacing, radius, typography, motion and layout |
| Dark | `themes/dark.json` | Dark semantic color overrides |
| High contrast light | `themes/high-contrast-light.json` | Light high-contrast overrides |
| High contrast dark | `themes/high-contrast-dark.json` | Dark high-contrast overrides |
| Compact density | `density/compact.json` | Compact spacing overrides |

The manifest records the canonical-source fingerprint, per-set token counts and file hashes. The export uses typed DTCG values, including structured sRGB colors, dimension objects, duration objects, font-family arrays and cubic Bézier arrays. CSS functions such as `clamp()` and non-standard dimension units remain string tokens rather than being mislabeled as DTCG dimensions.

## Import into Figma with Tokens Studio

1. Open the intended Figma design file and launch the Tokens Studio for Figma plugin.
2. In plugin settings, select the W3C DTCG token format.
3. Import the JSON files from `packages/tokens/figma-export/` as token sets. Keep the set names and paths recognizable.
4. Use the core set as the foundation. Apply dark/high-contrast/compact sets as overrides.
5. If the active Tokens Studio plan supports Themes, create:
   - Color mode: Light = core; Dark = core + dark; High contrast light = core + high-contrast-light; High contrast dark = core + dark + high-contrast-dark.
   - Density: Comfortable = core; Compact = core + compact.
6. Export the selected token sets or theme modes to Figma Variables/Styles. Inspect collection names, mode assignments, variable values and any unsupported token types before applying them to components.

Tokens Studio documents both W3C DTCG and its legacy token format. It also documents importing existing Figma Variables and exporting themes to Figma Variables. Theme-based export may depend on the plugin plan; token sets remain the portable baseline. See:
- https://docs.tokens.studio/manage-settings/token-format
- https://documentation.tokens.studio/getting-started/setting-up-studio/import-from-figma-variables
- https://docs.tokens.studio/figma/export/themes
- https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/
- https://www.w3.org/community/reports/design-tokens/CG-FINAL-color-20251028/

## Review changes coming back from Figma

Export the edited token set from Tokens Studio as JSON. Then review it against the matching canonical set:

```bash
python3 scripts/figma_tokens.py review \
  --input /path/to/figma-export.json \
  --set core \
  --output /tmp/figma-token-review.md
```

Allowed set names: `core`, `dark`, `high-contrast-light`, `high-contrast-dark`, `compact`.

The reviewer accepts W3C DTCG and Tokens Studio legacy `value/type` JSON. It reports changed, added, missing and type-mismatched tokens, plus source/import SHA-256 fingerprints.

**Review is deliberately read-only.** It never overwrites canonical JSON, CSS, or Figma variables. Inspect each difference, update the canonical token source and corresponding CSS intentionally, then run:

```bash
python3 scripts/validate_design_tokens.py
python3 scripts/figma_tokens.py export
python3 scripts/figma_tokens.py check
```

Commit the canonical source, generated DTCG sets and CSS together after reviewing contrast, theme behavior and component impact.

## Boundaries

- No live Figma file has been modified by this workflow.
- No Figma API credentials or personal access tokens are stored in the repository.
- Exporting JSON does not prove that every token type maps to a Figma Variable or Style; inspect the actual plugin export and Figma file.
- Figma Variables support and Tokens Studio theme features vary by account plan and plugin version.
- The import reviewer is a change detector, not an automatic merge engine. Human review remains required before canonical tokens change.
