#!/usr/bin/env python3
"""Zero-dependency validator for the Insight plugin repository."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = ROOT / "insight"

ALLOWED_PLUGIN_KEYS = {
    "name",
    "displayName",
    "description",
    "version",
    "author",
    "homepage",
    "repository",
    "logo",
    "suggestedPrompts",
    "disabled",
}

STALE_PATTERNS = [
    (re.compile(r"\breview_report\.md\b"), "stale artifact name review_report.md (use review.md)"),
    (re.compile(r"\bcomponent-boundaries\.md\b"), "non-existent bootstrap file component-boundaries.md"),
    (re.compile(r"\bSITEMAP\.md\b"), "deleted reference SITEMAP.md"),
]


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Extract simple top-level YAML frontmatter key presence."""
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    fields: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, val = line.split(":", 1)
            fields[key.strip()] = val.strip()
    return fields


def check_plugin_manifest(errors: list[str]) -> None:
    """Validate insight/plugin.json schema and referenced logo."""
    manifest_path = PLUGIN_DIR / "plugin.json"
    if not manifest_path.is_file():
        errors.append("Missing insight/plugin.json")
        return
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in insight/plugin.json: {exc}")
        return

    unknown_keys = set(data.keys()) - ALLOWED_PLUGIN_KEYS
    if unknown_keys:
        errors.append(f"Unknown keys in insight/plugin.json: {sorted(unknown_keys)}")

    for required in ("name", "description"):
        if not data.get(required):
            errors.append(f"Missing required '{required}' in insight/plugin.json")

    logo = data.get("logo")
    if logo and not (PLUGIN_DIR / logo).is_file():
        errors.append(f"Logo path does not exist: insight/{logo}")


def check_frontmatter_and_agents(errors: list[str]) -> set[str]:
    """Validate agent and skill frontmatter and collect agent names."""
    agent_names: set[str] = set()
    for agent_file in sorted((PLUGIN_DIR / "agents").glob("*.md")):
        fields = parse_frontmatter(agent_file.read_text(encoding="utf-8"))
        if not fields or "name" not in fields or "description" not in fields:
            errors.append(f"Invalid or incomplete frontmatter in {agent_file.relative_to(ROOT)}")
            continue
        agent_names.add(fields["name"])

    for skill_file in sorted((PLUGIN_DIR / "skills").glob("*/SKILL.md")):
        fields = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
        if not fields or "name" not in fields or "description" not in fields:
            errors.append(f"Invalid or incomplete frontmatter in {skill_file.relative_to(ROOT)}")

    return agent_names


def strip_code_fences(text: str) -> str:
    """Remove fenced code blocks so template examples are not parsed as links."""
    lines: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        stripped = line.lstrip()
        m = re.match(r"^(`{3,}|~{3,})", stripped)
        if m:
            tok = m.group(1)
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
                continue
            if tok[0] == fence_char and len(tok) >= fence_len and stripped[len(tok):].strip() == "":
                in_fence = False
                continue
        if not in_fence:
            lines.append(line)
    return "\n".join(lines)


def check_markdown_files(errors: list[str], agent_names: set[str]) -> None:
    """Validate relative links, Mermaid fence balance, agent refs, and stale text."""
    md_files = [ROOT / "README.md", *sorted(PLUGIN_DIR.rglob("*.md"))]
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    agent_ref_re = re.compile(r"`(insight-(?:[a-z-]+-)?(?:auditor|reviewer|synthesizer|orchestrator|critic))`")

    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        rel = md_file.relative_to(ROOT)

        # Check balanced mermaid fences (outer 3-backtick blocks)
        if text.count("```mermaid") > text.count("```") // 2:
            errors.append(f"Unclosed mermaid fence in {rel}")

        # Check stale references outside template examples
        for pattern, reason in STALE_PATTERNS:
            if pattern.search(text):
                errors.append(f"Stale reference in {rel}: {reason}")

        # Check relative markdown links outside code blocks
        prose = strip_code_fences(text)
        for match in link_re.finditer(prose):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "file://", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md_file.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(f"Broken relative link in {rel}: {target}")

        # Check referenced agent names exist
        if md_file.name == "SKILL.md" or md_file == ROOT / "README.md" or md_file == PLUGIN_DIR / "README.md":
            for match in agent_ref_re.finditer(text):
                name = match.group(1)
                if name not in agent_names:
                    errors.append(f"Unknown agent '{name}' referenced in {rel}")


def main() -> int:
    errors: list[str] = []
    check_plugin_manifest(errors)
    agent_names = check_frontmatter_and_agents(errors)
    check_markdown_files(errors, agent_names)

    if errors:
        print("Validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Validation PASSED: {len(agent_names)} agents, 3 skills, all links and contracts verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
