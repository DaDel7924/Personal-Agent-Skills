#!/usr/bin/env python3
"""Build the private Task Compass plugin from the shared repository sources."""
from __future__ import annotations

import argparse
import base64
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OVERLAY = ROOT / "platforms" / "chatgpt"

# These are the single authoritative shared sources. Do not duplicate them
# manually in the ChatGPT overlay.
SHARED = {
    "skills/reframe/SKILL.md": "skills/reframe/SKILL.md",
    "skills/sharpen/SKILL.md": "skills/sharpen/SKILL.md",
    "skills/grill-me/references/grilling.md": "skills/grilling/SKILL.md",
    "LICENSE": "THIRD_PARTY_LICENSES.md",
}

# Host-specific metadata and UI settings only. Skill entry points and the
# legacy manifest are generated from canonical sources below.
ADAPTER_FILES = (
    "plugin.json",
    "README.md",
    "skills/grill-me/agents/openai.yaml",
    "skills/reframe/agents/openai.yaml",
    "skills/sharpen/agents/openai.yaml",
    "skills/task-compass/agents/openai.yaml",
)


# Only host-specific path/loading sentences differ from the canonical root
# instructions. If an upstream edit changes an anchor, fail rather than
# silently generating a stale or incorrect adaptation.
ENTRY_ADAPTATIONS = {
    "skills/grill-me/SKILL.md": (
        ("Read and follow [grilling/SKILL.md](../grilling/SKILL.md), resolving the path from this SKILL.md's directory. Use the bundled grilling core exactly once; do not re-run a duplicate interview.", "Read and follow [grilling.md](references/grilling.md) in this skill directory."),
    ),
    "skills/task-compass/SKILL.md": (
        ("按所选阶段使用本 Personal-Agent-Skills 插件包内的技能（不要调用其他目录的同名技能）。用户主动调用 `/task-compass` 即请求按需调度。优先读取下列实际 SKILL.md 文件（路径相对于本 SKILL.md 所在目录），按其完整内容行事；如宿主提供可明确指向本包组件的调用机制，也可使用该机制。", "按所选阶段使用同一 Task Compass 包内的技能（不是选择仍保留的同名独立插件）。优先使用宿主提供的、在当前包内明确指向该技能的调用机制。若宿主没有对应机制，而允许读取技能文件，则相对于本 SKILL.md 所在目录读取下列实际文件，按其完整内容行事："),
        ("- Grill Me：`../grill-me/SKILL.md`，再按该入口读取同包唯一的 `../grilling/SKILL.md` 核心。", "- Grill Me：`../grill-me/SKILL.md`，再按该文件读取其目录下的 `references/grilling.md`。"),
    ),
}

def adapt_entry(path: str) -> bytes:
    text = (ROOT / path).read_bytes().decode("utf-8")
    for source, target in ENTRY_ADAPTATIONS[path]:
        if text.count(source) != 1:
            raise ValueError(f"Host adaptation anchor must occur exactly once: {path}")
        text = text.replace(source, target, 1)
    return text.encode("utf-8")

def legacy_manifest(manifest: dict) -> bytes:
    """Generate the Codex compatibility manifest from the portable manifest."""
    legacy = {"interface": manifest["extensions"]["com.openai"]["interface"]}
    for field in ("name", "version", "description", "author", "keywords", "license", "homepage", "repository"):
        if field in manifest:
            legacy[field] = manifest[field]
    legacy["skills"] = "./skills"
    return (json.dumps(legacy, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

def build_files() -> tuple[dict[str, bytes], str]:
    files = {p: (OVERLAY / p).read_bytes() for p in ADAPTER_FILES}
    for dest, source in SHARED.items():
        if (OVERLAY / dest).exists():
            raise ValueError(f"Repeated shared source in overlay: {dest}")
        files[dest] = (ROOT / source).read_bytes()
    files["assets/icon.png"] = base64.b64decode(
        (OVERLAY / "assets" / "icon.png.b64").read_text(encoding="utf-8").strip(),
        validate=True,
    )
    if not files["assets/icon.png"].startswith(bytes.fromhex("89504e470d0a1a0a")):
        raise ValueError("Invalid PNG icon")
    for path in ENTRY_ADAPTATIONS:
        if (OVERLAY / path).exists():
            raise ValueError(f"Repeated derived skill entry in overlay: {path}")
        files[path] = adapt_entry(path)
    if (OVERLAY / ".codex-plugin/plugin.json").exists():
        raise ValueError("Repeated derived compatibility manifest in overlay")
    manifest = json.loads(files["plugin.json"])
    files[".codex-plugin/plugin.json"] = legacy_manifest(manifest)
    legacy = json.loads(files[".codex-plugin/plugin.json"])
    version = manifest["version"]
    if manifest.get("$schema") != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json":
        raise ValueError("Invalid Agent Plugins manifest schema")
    if manifest["name"] != "task-compass" or legacy["name"] != manifest["name"]:
        raise ValueError("Plugin name mismatch")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version) or version != legacy["version"]:
        raise ValueError("Plugin version mismatch")
    interface = manifest["extensions"]["com.openai"]["interface"]
    if interface != legacy["interface"]:
        raise ValueError("Manifest presentation mismatch")
    for field in ("logo", "composerIcon"):
        if interface[field].removeprefix("./") not in files:
            raise ValueError(f"Missing asset: {field}")
    expected = {"reframe", "grill-me", "sharpen", "task-compass"}
    actual = {
        p.split("/")[1]
        for p in files
        if re.fullmatch(r"skills/[^/]+/SKILL\.md", p)
    }
    if actual != expected:
        raise ValueError("Skill inventory mismatch")
    for name in expected:
        p = f"skills/{name}/SKILL.md"
        text = files[p].decode("utf-8")
        if not text.startswith("---\n") or f"\nname: {name}\n" not in text:
            raise ValueError(f"Invalid skill frontmatter: {name}")
    if b"every fact looked up" not in files["skills/grill-me/references/grilling.md"]:
        raise ValueError("Missing approved final fact-check requirement")
    if b"Don't block on it" not in files["skills/grill-me/references/grilling.md"]:
        raise ValueError("Missing approved non-blocking investigation requirement")
    for p in files:
        if p.startswith("rules/") or p.endswith(".b64"):
            raise ValueError("Unexpected Antigravity rule or source asset in package")
    return files, version

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="ZIP output path")
    parser.add_argument("--check", action="store_true", help="Validate source layout without writing a ZIP")
    args = parser.parse_args()
    files, version = build_files()
    if args.check:
        print(f"Task Compass {version}: validated {len(files)} files")
        return 0
    out = args.output or ROOT / "dist" / f"task-compass-{version}.zip"
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(files):
            item = zipfile.ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            item.compress_type = zipfile.ZIP_DEFLATED
            item.external_attr = 0o100644 << 16
            z.writestr(item, files[path])
    with zipfile.ZipFile(out) as z:
        if z.testzip() is not None or set(z.namelist()) != set(files):
            raise ValueError("Generated archive failed verification")
        for path, expected in files.items():
            if z.read(path) != expected:
                raise ValueError(f"Archive content mismatch: {path}")
    print(f"Task Compass {version}: {out.resolve()}")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        sys.exit(1)
