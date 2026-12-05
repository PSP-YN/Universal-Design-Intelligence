#!/usr/bin/env python3
"""Validate WCAG contrast pairs used by the UDI semantic token and badge system."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOKENS = ROOT / "packages" / "tokens" / "tokens.json"
COMPONENTS = ROOT / "packages" / "tokens" / "components.css"


def luminance(value: str) -> float:
    if len(value) != 7 or not value.startswith("#"):
        raise ValueError(f"Expected #RRGGBB, received {value!r}")
    channels = [int(value[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4 for channel in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(foreground: str, background: str) -> float:
    high, low = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def main() -> int:
    tokens = json.loads(TOKENS.read_text(encoding="utf-8"))
    colors = tokens["color"]
    semantic = colors["semantic"]
    failures: list[str] = []
    checks: list[tuple[str, str, str, float]] = []

    def add(label: str, foreground: str, background: str, minimum: float = 4.5) -> None:
        checks.append((label, foreground, background, minimum))

    # Normal-size semantic text and controls in the light theme.
    for name in ("text", "text-muted", "action", "success", "warning", "danger", "info"):
        background = semantic["surface-muted"] if name == "text-muted" else semantic["surface"]
        add(f"light/{name}", semantic[name], background)
    add("light/on-action", semantic["on-action"], semantic["action"])
    add("light/focus-indicator", semantic["focus"], semantic["surface"], 3.0)

    # Dark theme values inherit the dark surface for all text/focus pairs.
    dark = tokens["themes"]["dark"]
    for name in ("text", "text-muted", "action"):
        add(f"dark/{name}", dark[name], dark["surface"])
    add("dark/on-action", dark["on-action"], dark["action"])
    add("dark/focus-indicator", dark["focus"], dark["surface"], 3.0)

    # High-contrast overrides are applied over the corresponding theme surface.
    high_light = tokens["themes"]["high-contrast-light"]
    high_dark = tokens["themes"]["high-contrast-dark"]
    for name in ("text", "text-muted"):
        add(f"high-contrast-light/{name}", high_light[name], semantic["surface"])
        add(f"high-contrast-dark/{name}", high_dark[name], dark["surface"])
    add("high-contrast-light/focus-indicator", high_light["focus"], semantic["surface"], 3.0)
    add("high-contrast-dark/focus-indicator", high_dark["focus"], dark["surface"], 3.0)

    # Read badge foreground/background colors from the actual component CSS so
    # the audit fails when a designer changes a badge without updating contrast.
    component_css = COMPONENTS.read_text(encoding="utf-8")

    def badge_colors(selector: str) -> tuple[str, str]:
        match = re.search(re.escape(selector) + r"\s*\{([^}]*)\}", component_css)
        if not match:
            raise ValueError(f"Missing CSS rule for {selector}")
        declarations = match.group(1)
        foreground = re.search(r"\bcolor:\s*(#[0-9a-fA-F]{6})", declarations)
        background = re.search(r"\bbackground:\s*(#[0-9a-fA-F]{6})", declarations)
        if not foreground or not background:
            raise ValueError(f"Missing literal foreground/background colors in {selector}")
        return foreground.group(1), background.group(1)

    for theme, prefix in (("light", ""), ("dark", ':root[data-theme="dark"] ')):
        for variant in ("success", "warning", "danger", "info"):
            selector = prefix + f".udi-badge--{variant}"
            foreground, background = badge_colors(selector)
            add(f"{theme}/{variant}-badge", foreground, background)

    for label, foreground, background, minimum in checks:
        try:
            value = contrast(foreground, background)
        except ValueError as error:
            failures.append(f"{label}: {error}")
            continue
        if value < minimum:
            failures.append(f"{label}: {value:.2f}:1 is below {minimum:.1f}:1")
        else:
            print(f"PASS {label}: {value:.2f}:1 (minimum {minimum:.1f}:1)")

    if failures:
        print("\nContrast validation failed:", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1

    print(f"\nUDI design-token contrast audit passed: {len(checks)} color-pair checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
