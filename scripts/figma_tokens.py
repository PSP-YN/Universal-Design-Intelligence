#!/usr/bin/env python3
"""Export UDI's canonical tokens to Tokens Studio/W3C DTCG and review Figma imports safely."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "packages" / "tokens" / "tokens.json"
EXPORT_DIR = ROOT / "packages" / "tokens" / "figma-export"
DTCG_SCHEMA = "https://www.designtokens.org/schemas/2025.10/format.json"
EXPORT_FORMAT = "Tokens Studio W3C DTCG token sets"
SET_FILES = {
    "core": "core.json",
    "dark": "themes/dark.json",
    "high-contrast-light": "themes/high-contrast-light.json",
    "high-contrast-dark": "themes/high-contrast-dark.json",
    "compact": "density/compact.json",
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def token(value: Any, token_type: str, description: str) -> dict[str, Any]:
    return {"$type": token_type, "$value": value, "$description": description}


def color_value(value: str) -> dict[str, Any]:
    if not re.fullmatch(r"#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?", value):
        raise ValueError(f"Unsupported color value: {value!r}")
    rgb = value[1:7]
    components = [int(rgb[index:index + 2], 16) / 255 for index in (0, 2, 4)]
    alpha = int(value[7:9], 16) / 255 if len(value) == 9 else 1.0
    return {"colorSpace": "srgb", "components": components, "alpha": alpha, "hex": f"#{rgb.lower()}"}


def dimension_value(value: str) -> dict[str, Any]:
    match = re.fullmatch(r"([+-]?(?:\d+(?:\.\d*)?|\.\d+))(px|rem)", value)
    if not match:
        raise ValueError(f"Unsupported DTCG dimension: {value!r}; only px and rem are supported")
    number = float(match.group(1))
    if number.is_integer():
        number = int(number)
    return {"value": number, "unit": match.group(2)}


def duration_value(value: str) -> dict[str, Any]:
    match = re.fullmatch(r"([+-]?(?:\d+(?:\.\d*)?|\.\d+))(ms|s)", value)
    if not match:
        raise ValueError(f"Unsupported DTCG duration: {value!r}")
    number = float(match.group(1))
    if number.is_integer():
        number = int(number)
    return {"value": number, "unit": match.group(2)}


def font_family_value(value: str) -> list[str]:
    parts = re.findall(r'"([^"]+)"|\'([^\']+)\'|([^,]+)', value)
    return [next(part for part in match if part).strip() for match in parts]


def typed_group(values: dict[str, Any], token_type: str, description: str) -> dict[str, Any]:
    converted = {}
    for name, value in values.items():
        if token_type == "color":
            value = color_value(value)
        elif token_type == "dimension":
            value = dimension_value(value)
        elif token_type == "duration":
            value = duration_value(value)
        converted[name] = token(value, token_type, f"{description}: {name}")
    return converted


def cubic_bezier(value: str) -> list[float]:
    match = re.fullmatch(r"cubic-bezier\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*\)", value)
    if not match:
        raise ValueError(f"Unsupported easing token: {value!r}")
    result = [float(part) for part in match.groups()]
    if not (0 <= result[0] <= 1 and 0 <= result[2] <= 1):
        raise ValueError(f"Cubic-bezier x coordinates must be between 0 and 1: {value!r}")
    return result


def dtcg_root(groups: dict[str, Any]) -> dict[str, Any]:
    return {"$schema": DTCG_SCHEMA, **groups}


def build_sets(source: dict[str, Any]) -> dict[str, dict[str, Any]]:
    colors = source["color"]
    core = {
        "color": {
            "primitive": {
                group: typed_group(values, "color", f"Primitive {group} color")
                for group, values in colors["primitive"].items()
            },
            "semantic": typed_group(colors["semantic"], "color", "Semantic color"),
        },
        "spacing": typed_group(source["spacing"], "dimension", "Spacing scale"),
        "radius": typed_group(source["radius"], "dimension", "Corner radius"),
        "typography": {},
        "motion": {},
        "layout": {},
    }

    typography = source["typography"]
    for name, value in typography.items():
        if name.startswith("font-family-"):
            token_type = "fontFamily"
            value = font_family_value(value)
        elif name.startswith("size-") and "clamp(" not in str(value):
            token_type = "dimension"
            value = dimension_value(value)
        elif name.startswith("size-"):
            token_type = "string"
        elif name.startswith("line-"):
            token_type = "number"
            value = float(value)
        else:
            token_type = "string"
        core["typography"][name] = token(value, token_type, f"Typography token: {name}")

    for name, value in source["motion"].items():
        if name.startswith("duration-"):
            token_type = "duration"
            value = duration_value(value)
        elif name == "ease-standard":
            token_type = "cubicBezier"
            value = cubic_bezier(value)
        else:
            token_type = "string"
        core["motion"][name] = token(value, token_type, f"Motion token: {name}")

    for name, value in source["layout"].items():
        if "clamp(" in str(value) or name == "reading-max":
            token_type = "string"
        else:
            token_type = "dimension"
            value = dimension_value(value)
        core["layout"][name] = token(value, token_type, f"Layout token: {name}")

    sets: dict[str, dict[str, Any]] = {"core": dtcg_root(core)}
    for theme_name, values in source["themes"].items():
        sets[theme_name] = dtcg_root({
            "color": {
                "semantic": typed_group(values, "color", f"{theme_name} semantic color")
            }
        })
    sets["compact"] = dtcg_root({
        "spacing": typed_group(source["density"]["compact"], "dimension", "Compact density spacing")
    })
    return sets


def flatten_tokens(node: Any, prefix: tuple[str, ...] = (), inherited_type: str | None = None):
    """Read both W3C DTCG ($value/$type) and Tokens Studio legacy (value/type) leaves."""
    if not isinstance(node, dict):
        return
    local_type = node.get("$type", node.get("type", inherited_type))
    value_key = "$value" if "$value" in node else ("value" if "value" in node else None)
    if value_key is not None:
        yield ".".join(prefix), local_type, node[value_key]
        return
    for key, value in node.items():
        if key.startswith("$") or key in {"type", "description", "extensions"}:
            continue
        yield from flatten_tokens(value, prefix + (key,), local_type)


def token_count(value: dict[str, Any]) -> int:
    return sum(1 for _ in flatten_tokens(value))


TYPE_ALIASES = {
    "fontFamilies": "fontFamily",
    "fontSizes": "dimension",
    "lineHeights": "number",
    "durations": "duration",
    "borderRadius": "dimension",
    "spacing": "dimension",
}


def normalize_import_value(token_type: str | None, value: Any) -> Any:
    if token_type == "color" and isinstance(value, str):
        return color_value(value)
    if token_type == "color" and isinstance(value, dict):
        if value.get("hex"):
            color = color_value(value["hex"])
            color["alpha"] = value.get("alpha", color["alpha"])
            return color
        if value.get("colorSpace") == "srgb" and isinstance(value.get("components"), list) and len(value["components"]) == 3:
            components = value["components"]
            hex_value = "#" + "".join(f"{round(max(0, min(1, part)) * 255):02x}" for part in components)
            color = color_value(hex_value)
            color["alpha"] = value.get("alpha", 1.0)
            return color
    if token_type == "dimension" and isinstance(value, str):
        return dimension_value(value)
    if token_type == "duration" and isinstance(value, str):
        return duration_value(value)
    if token_type == "fontFamily" and isinstance(value, str):
        return font_family_value(value)
    if token_type == "cubicBezier" and isinstance(value, str):
        return cubic_bezier(value)
    return value


def load_source(path: Path = SOURCE) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"Cannot read canonical token source {path}: {error}") from error
    required = {"color", "spacing", "radius", "typography", "motion", "layout", "themes", "density"}
    missing = required - value.keys()
    if missing:
        raise ValueError(f"Canonical token source is missing groups: {', '.join(sorted(missing))}")
    return value


def validate_dtcg_set(set_name: str, document: dict[str, Any]) -> None:
    allowed = {"color", "dimension", "duration", "fontFamily", "cubicBezier", "number", "string"}
    for name, token_type, value in flatten_tokens(document):
        if token_type not in allowed:
            raise ValueError(f"{set_name}.{name}: unsupported DTCG token type {token_type!r}")
        if token_type == "color":
            if not isinstance(value, dict) or value.get("colorSpace") != "srgb":
                raise ValueError(f"{set_name}.{name}: color must use a structured sRGB value")
            components = value.get("components")
            if not isinstance(components, list) or len(components) != 3 or any(not isinstance(part, (int, float)) or isinstance(part, bool) or not 0 <= part <= 1 for part in components):
                raise ValueError(f"{set_name}.{name}: sRGB components must be three numbers between 0 and 1")
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(value.get("hex", ""))):
                raise ValueError(f"{set_name}.{name}: color fallback must be six-digit hex")
            if not isinstance(value.get("alpha", 1), (int, float)) or not 0 <= value.get("alpha", 1) <= 1:
                raise ValueError(f"{set_name}.{name}: alpha must be between 0 and 1")
        elif token_type in {"dimension", "duration"}:
            units = {"px", "rem"} if token_type == "dimension" else {"ms", "s"}
            if not isinstance(value, dict) or not isinstance(value.get("value"), (int, float)) or isinstance(value.get("value"), bool) or value.get("unit") not in units:
                raise ValueError(f"{set_name}.{name}: invalid {token_type} value {value!r}")
        elif token_type == "fontFamily":
            if not (isinstance(value, str) or isinstance(value, list) and value and all(isinstance(item, str) for item in value)):
                raise ValueError(f"{set_name}.{name}: fontFamily must be a string or non-empty string array")
        elif token_type == "cubicBezier":
            if not isinstance(value, list) or len(value) != 4 or any(not isinstance(part, (int, float)) or isinstance(part, bool) for part in value) or not (0 <= value[0] <= 1 and 0 <= value[2] <= 1):
                raise ValueError(f"{set_name}.{name}: cubicBezier must contain four numbers with x values between 0 and 1")
        elif token_type == "number":
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                raise ValueError(f"{set_name}.{name}: number token must be numeric")
        elif token_type == "string" and not isinstance(value, str):
            raise ValueError(f"{set_name}.{name}: string token must be a string")


def render_exports(source: dict[str, Any]) -> tuple[dict[str, bytes], dict[str, Any]]:
    sets = build_sets(source)
    for name, document in sets.items():
        validate_dtcg_set(name, document)
    files = {SET_FILES[name]: json_bytes(value) for name, value in sets.items()}
    source_hash = sha256(json_bytes(source))
    manifest = {
        "name": "UDI Figma token handoff",
        "format": EXPORT_FORMAT,
        "source": "packages/tokens/tokens.json",
        "sourceSha256": source_hash,
        "tokenSets": [
            {
                "name": name,
                "path": SET_FILES[name],
                "tokenCount": token_count(sets[name]),
                "sha256": sha256(files[SET_FILES[name]]),
            }
            for name in SET_FILES
        ],
        "importNote": "Import the JSON token sets in Tokens Studio for Figma with W3C DTCG format enabled. Review themes and modes before exporting variables.",
    }
    files["manifest.json"] = json_bytes(manifest)
    return files, manifest


def export_tokens(output_dir: Path = EXPORT_DIR) -> tuple[int, str]:
    source = load_source()
    files, manifest = render_exports(source)
    for relative, content in files.items():
        target = output_dir / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    return sum(item["tokenCount"] for item in manifest["tokenSets"]), manifest["sourceSha256"]


def check_exports(output_dir: Path = EXPORT_DIR) -> list[str]:
    files, _ = render_exports(load_source())
    errors = []
    for relative, expected in files.items():
        target = output_dir / relative
        if not target.is_file():
            errors.append(f"Missing generated export: {relative}")
        elif target.read_bytes() != expected:
            errors.append(f"Stale generated export: {relative}")
    return errors


def review_import(input_path: Path, set_name: str, source_path: Path = SOURCE) -> str:
    if set_name not in SET_FILES:
        raise ValueError(f"Unknown token set {set_name!r}; choose one of: {', '.join(SET_FILES)}")
    try:
        imported_json = json.loads(input_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"Cannot read imported token file {input_path}: {error}") from error

    if not isinstance(imported_json, dict):
        raise ValueError("Imported token file must contain a JSON object")
    source = load_source(source_path)
    expected_sets = build_sets(source)
    expected = {
        name: (token_type, normalize_import_value(token_type, value))
        for name, token_type, value in flatten_tokens(expected_sets[set_name])
    }
    imported = {}
    for name, token_type, value in flatten_tokens(imported_json):
        token_type = TYPE_ALIASES.get(token_type, token_type)
        comparison_type = expected[name][0] if name in expected else token_type
        imported[name] = (token_type, normalize_import_value(comparison_type, value))
    source_hash = sha256(json_bytes(source))
    import_hash = sha256(input_path.read_bytes())

    changed: list[tuple[str, Any, Any]] = []
    added: list[tuple[str, Any]] = []
    missing: list[str] = []
    type_mismatch: list[tuple[str, str | None, str | None]] = []
    for name, (token_type, value) in imported.items():
        if name not in expected:
            added.append((name, value))
            continue
        expected_type, expected_value = expected[name]
        if token_type and expected_type and token_type != expected_type:
            type_mismatch.append((name, expected_type, token_type))
        if value != expected_value:
            changed.append((name, expected_value, value))
    for name in expected:
        if name not in imported:
            missing.append(name)

    lines = [
        "# Figma token import review",
        "",
        f"- Token set: {set_name}",
        f"- Source SHA-256: {source_hash}",
        f"- Import SHA-256: {import_hash}",
        f"- Changed: {len(changed)}",
        f"- Added: {len(added)}",
        f"- Missing: {len(missing)}",
        f"- Type mismatches: {len(type_mismatch)}",
        "",
        "> Review only. This command never modifies canonical tokens or CSS files.",
        "",
    ]
    if changed:
        lines += ["## Changed values", "", "| Token | Current | Imported |", "|---|---|---|"]
        lines += [f"| {name} | {old} | {new} |" for name, old, new in changed]
        lines.append("")
    if added:
        lines += ["## New tokens (not in canonical source)", ""]
        lines += [f"- {name}: {value}" for name, value in added]
        lines.append("")
    if missing:
        lines += ["## Missing from import", ""]
        lines += [f"- {name}" for name in missing]
        lines.append("")
    if type_mismatch:
        lines += ["## Type mismatches", "", "| Token | Expected | Imported |", "|---|---|---|"]
        lines += [f"| {name} | {expected_type} | {actual_type} |" for name, expected_type, actual_type in type_mismatch]
        lines.append("")
    if not (changed or added or missing or type_mismatch):
        lines += ["No differences detected. The imported token set matches the canonical export.", ""]
    lines += [
        "## Safe next step",
        "",
        "Inspect every difference and its effect on the contrast audit, theme modes and component CSS. Update the canonical JSON and CSS intentionally in a reviewed commit; do not replace the source file wholesale from a plugin export.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    export_parser = subparsers.add_parser("export", help="Generate DTCG JSON token sets for Tokens Studio")
    export_parser.add_argument("--output", type=Path, default=EXPORT_DIR)
    check_parser = subparsers.add_parser("check", help="Check whether committed Figma exports match canonical tokens")
    check_parser.add_argument("--output", type=Path, default=EXPORT_DIR)
    review_parser = subparsers.add_parser("review", help="Compare a Tokens Studio/Figma JSON import without modifying source files")
    review_parser.add_argument("--input", type=Path, required=True)
    review_parser.add_argument("--set", choices=sorted(SET_FILES), required=True)
    review_parser.add_argument("--source", type=Path, default=SOURCE)
    review_parser.add_argument("--output", type=Path)

    args = parser.parse_args()
    try:
        if args.command == "export":
            count, source_hash = export_tokens(args.output)
            print(f"Exported {count} tokens to {args.output}")
            print(f"Canonical source SHA-256: {source_hash}")
            return 0
        if args.command == "check":
            errors = check_exports(args.output)
            if errors:
                for error in errors:
                    print(f"FAIL {error}", file=sys.stderr)
                return 1
            print("Figma token exports are current.")
            return 0
        report = review_import(args.input, args.set, args.source)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(report, encoding="utf-8")
            print(f"Review written to {args.output}")
        else:
            print(report)
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
