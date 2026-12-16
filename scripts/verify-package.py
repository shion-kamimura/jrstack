#!/usr/bin/env python3
"""Reproduce package syntax and internal-reference checks for jrstack."""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_URL = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
ERRORS: list[str] = []
NOTES: list[str] = []


def error(msg: str) -> None:
    ERRORS.append(msg)


def note(msg: str) -> None:
    NOTES.append(msg)


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        error(f"{path.relative_to(ROOT)}: frontmatter がない")
        return {}
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            error(f"{path.relative_to(ROOT)}: frontmatter 行を解釈できない: {line!r}")
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def check_plugin_json() -> None:
    path = ROOT / "plugin.json"
    if not path.is_file():
        error("plugin.json が無い")
        return
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        error(f"plugin.json: JSON 不正: {exc}")
        return

    with urllib.request.urlopen(SCHEMA_URL, timeout=30) as response:
        schema = json.load(response)

    if manifest.get("$schema") != schema["properties"]["$schema"]["const"]:
        error("plugin.json: $schema が Agent Plugins 1.0.0 と一致しない")
    if "name" not in manifest:
        error("plugin.json: name が無い")
    else:
        pattern = schema["properties"]["name"]["pattern"]
        if not re.match(pattern, manifest["name"]):
            error(f"plugin.json: name がパターンに合わない: {manifest['name']!r}")
    allowed = set(schema["properties"])
    extras = set(manifest) - allowed
    if extras:
        error(f"plugin.json: 許可されていないフィールド: {sorted(extras)}")
    note(f"plugin.json: name={manifest.get('name')} version={manifest.get('version')}")


def check_claude_marketplace() -> None:
    """Confirm the Claude Code marketplace exposes the repo root as the same plugin."""
    path = ROOT / ".claude-plugin" / "marketplace.json"
    if not path.is_file():
        error(".claude-plugin/marketplace.json が無い")
        return
    try:
        marketplace = json.loads(path.read_text(encoding="utf-8"))
        manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        error(f".claude-plugin/marketplace.json: 読み込めない: {exc}")
        return

    entries = [p for p in marketplace.get("plugins", []) if p.get("name") == manifest.get("name")]
    if len(entries) != 1:
        error(f".claude-plugin/marketplace.json: name={manifest.get('name')!r} のエントリが1件ではない")
        return
    entry = entries[0]
    if entry.get("source") != "./":
        error(f".claude-plugin/marketplace.json: source がリポジトリルート './' ではない: {entry.get('source')!r}")
    for key in ("version", "description", "license"):
        if entry.get(key) != manifest.get(key):
            error(f".claude-plugin/marketplace.json: {key} が plugin.json と不一致")
    note(f"marketplace.json: {marketplace.get('name')} -> {entry['name']}@{entry.get('version')}")


def check_skills() -> list[Path]:
    skills_dir = ROOT / "skills"
    if not skills_dir.is_dir():
        error("skills/ が無い")
        return []

    skill_files = sorted(p for p in skills_dir.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if not skill_files:
        error("skills/*/SKILL.md が1件も無い")

    for skill_dir in skill_files:
        skill = skill_dir / "SKILL.md"
        data = parse_frontmatter(skill)
        rel = skill.relative_to(ROOT)
        if "name" not in data:
            error(f"{rel}: name が無い")
        elif data["name"] != skill_dir.name:
            error(f"{rel}: name={data['name']!r} がディレクトリ名 {skill_dir.name!r} と不一致")
        if "description" not in data or not data["description"]:
            error(f"{rel}: description が無い")
        if skill_dir.name == "jr-mode":
            if data.get("disable-model-invocation") != "true":
                error(f"{rel}: disable-model-invocation: true が必要")
            else:
                note("jr-mode: disable-model-invocation=true")

    # Agent Plugins discovers only immediate children; nested SKILL.md must not appear deeper.
    nested = [
        p.relative_to(ROOT)
        for p in skills_dir.rglob("SKILL.md")
        if p.parent.parent != skills_dir
    ]
    if nested:
        error(f"skills/ の直下以外に SKILL.md がある: {nested}")

    note(f"skills: {len(skill_files)} 件")
    return [d / "SKILL.md" for d in skill_files]


def check_agents() -> list[Path]:
    agents_dir = ROOT / "agents"
    if not agents_dir.is_dir():
        error("agents/ が無い")
        return []
    files = sorted(agents_dir.glob("*.md"))
    if not files:
        error("agents/*.md が無い")
    for path in files:
        data = parse_frontmatter(path)
        rel = path.relative_to(ROOT)
        if "name" not in data:
            error(f"{rel}: name が無い")
        elif data["name"] != path.stem:
            error(f"{rel}: name={data['name']!r} がファイル名 {path.stem!r} と不一致")
        if "description" not in data or not data["description"]:
            error(f"{rel}: description が無い")
    note(f"agents: {len(files)} 件")
    return files


def resolve_link(source: Path, target: str) -> Path | None:
    if target.startswith(("http://", "https://", "mailto:", "#")):
        return None
    cleaned = target.split("#", 1)[0].strip()
    if not cleaned:
        return None
    return (source.parent / cleaned).resolve()


def check_links(files: list[Path]) -> None:
    missing = 0
    checked = 0
    for path in files:
        text = path.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            resolved = resolve_link(path, target)
            if resolved is None:
                continue
            checked += 1
            if not resolved.exists():
                missing += 1
                error(
                    f"{path.relative_to(ROOT)}: 参照先が無い -> {target} "
                    f"(resolved {resolved.relative_to(ROOT) if ROOT in resolved.parents or resolved == ROOT else resolved})"
                )
    note(f"内部リンク: {checked} 件確認、欠落 {missing} 件")


def check_playbooks() -> None:
    playbooks = ROOT / "skills" / "jr-mode" / "playbooks"
    if not playbooks.is_dir():
        error("skills/jr-mode/playbooks/ が無い")
        return
    files = sorted(playbooks.glob("*.md"))
    if not files:
        error("Playbooks が無い")
    jr_mode = (ROOT / "skills" / "jr-mode" / "SKILL.md").read_text(encoding="utf-8")
    for path in files:
        rel = f"playbooks/{path.name}"
        if rel not in jr_mode and path.name not in jr_mode:
            note(f"jr-mode 本文に {rel} の明示参照が無い（工程選択で使う想定なら要確認）")
    note(f"playbooks: {len(files)} 件")


def check_local_install_layout() -> None:
    """Confirm the repo root looks like a loadable Agent Plugin directory."""
    required = [ROOT / "plugin.json", ROOT / "skills", ROOT / "agents"]
    for path in required:
        if not path.exists():
            error(f"配布ルートに必要パスが無い: {path.relative_to(ROOT)}")
    note("配布ルート: plugin.json + skills/ + agents/ を確認")


def main() -> int:
    check_plugin_json()
    check_claude_marketplace()
    skill_files = check_skills()
    agent_files = check_agents()
    check_playbooks()
    check_local_install_layout()

    markdown_files = skill_files + agent_files
    markdown_files += sorted((ROOT / "skills" / "jr-mode" / "playbooks").glob("*.md"))
    refs = sorted((ROOT / "skills").rglob("references/*.md"))
    markdown_files += refs
    check_links(markdown_files)

    print("== notes ==")
    for item in NOTES:
        print(f"- {item}")
    if ERRORS:
        print("== errors ==")
        for item in ERRORS:
            print(f"- {item}")
        print(f"FAIL ({len(ERRORS)} errors)")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
