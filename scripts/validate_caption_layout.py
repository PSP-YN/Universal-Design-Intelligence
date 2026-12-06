#!/usr/bin/env python3
"""Validate normalized caption boxes against editable conservative safe-zone presets."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config" / "caption-safe-zones.json"
HEX = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def luminance(color: str) -> float:
    if not HEX.fullmatch(color):
        raise ValueError(f"Invalid hex color: {color}")
    value = color.lstrip("#")
    if len(value) == 3:
        value = "".join(char * 2 for char in value)
    channels = [int(value[index:index + 2], 16) / 255 for index in (0, 2, 4)]
    linear = [channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4 for channel in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(foreground: str, background: str) -> float:
    a, b = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def validate_layout(data: dict, preset_name: str, config: dict) -> list[str]:
    errors: list[str] = []
    preset = config.get("presets", {}).get(preset_name)
    if preset is None:
        return [f"Unknown preset '{preset_name}'. Available: {', '.join(sorted(config.get('presets', {})))}"]
    canvas = data.get("canvas", {})
    width, height = canvas.get("width"), canvas.get("height")
    if not isinstance(width, (int, float)) or not isinstance(height, (int, float)) or width <= 0 or height <= 0:
        return ["canvas.width and canvas.height must be positive numbers."]
    ratio = width / height
    if abs(ratio - preset["aspectRatio"]) > preset.get("tolerance", 0.03):
        errors.append(f"Canvas aspect ratio {ratio:.4f} does not match preset {preset_name} ({preset['aspectRatio']:.4f}).")
    captions = data.get("captions")
    if not isinstance(captions, list) or not captions:
        return errors + ["captions must be a non-empty array."]
    safe = preset["safeRect"]
    sx1, sy1 = safe["x"], safe["y"]
    sx2, sy2 = sx1 + safe["width"], sy1 + safe["height"]
    for index, caption in enumerate(captions, 1):
        label = str(caption.get("id") or f"caption {index}")
        try:
            x, y, box_width, box_height = (float(caption[key]) for key in ("x", "y", "width", "height"))
        except (KeyError, TypeError, ValueError):
            errors.append(f"{label}: x, y, width and height must be numeric percentages.")
            continue
        if box_width <= 0 or box_height <= 0:
            errors.append(f"{label}: width and height must be positive.")
            continue
        if x < sx1 or y < sy1 or x + box_width > sx2 or y + box_height > sy2:
            errors.append(f"{label}: box ({x:g}, {y:g}, {box_width:g}, {box_height:g}) exceeds safe rectangle ({sx1:g}, {sy1:g}, {safe['width']:g}, {safe['height']:g}).")
        if x < 0 or y < 0 or x + box_width > 100 or y + box_height > 100:
            errors.append(f"{label}: box extends outside the canvas.")
        text = str(caption.get("text", ""))
        lines = text.splitlines() or [""]
        if not text.strip():
            errors.append(f"{label}: caption text is empty.")
        if len(lines) > 2:
            errors.append(f"{label}: {len(lines)} lines exceed the two-line default.")
        if any(len(line) > 42 for line in lines):
            errors.append(f"{label}: a line exceeds the 42-character review threshold.")
        foreground, background = caption.get("textColor"), caption.get("backgroundColor")
        if not foreground or not background:
            errors.append(f"{label}: textColor and backgroundColor are required for contrast review.")
        else:
            try:
                ratio_value = contrast_ratio(foreground, background)
                if ratio_value < 4.5:
                    errors.append(f"{label}: text contrast {ratio_value:.2f}:1 is below 4.5:1.")
            except ValueError as exc:
                errors.append(f"{label}: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON layout with canvas dimensions and normalized caption boxes")
    parser.add_argument("--preset", default="vertical-9x16", help="Safe-zone preset name from the config")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        config = json.loads(args.config.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}")
        return 2
    errors = validate_layout(data, args.preset, config)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        print(f"{len(errors)} caption layout issue(s). Review the preset: these margins are conservative design heuristics, not official platform guarantees.")
        return 1
    print(f"PASS: {len(data['captions'])} caption box(es) fit preset '{args.preset}' and pass basic text/contrast checks.")
    print("Reminder: review captions over actual footage and recheck current platform UI overlays before publishing.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
