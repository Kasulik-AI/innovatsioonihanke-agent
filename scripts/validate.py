#!/usr/bin/env python3
"""Repo validation: manifests, skills, version consistency, privacy scan."""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "innovatsioonihanke-agent"
SKILLS = PLUGIN / "skills"
EXPECTED_SKILLS = {
    "innovatsioonihanke-peajuhis", "probleemi-sonastamine", "turu-ja-pakkujate-kaardistus",
    "turu-uuringu-lahteulesanne", "innovatsioonihanke-riskid", "turu-uuringu-koondprotokoll",
    "probleemipohine-hanke-alusdokument",
}
errors = []


def err(msg):
    errors.append(msg)


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"{Path(path).relative_to(ROOT)}: invalid JSON ({e})")
        return {}


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


# 1. manifests
market = load(ROOT / ".claude-plugin/marketplace.json")
claude = load(PLUGIN / ".claude-plugin/plugin.json")
codex = load(PLUGIN / ".codex-plugin/plugin.json")
copilot_manifest = load(ROOT / "copilot/source/manifest.json")
copilot_agent = load(ROOT / "copilot/source/declarativeAgent.json")

versions = {
    "marketplace": market.get("version"),
    "marketplace.plugins[0]": (market.get("plugins") or [{}])[0].get("version"),
    "claude plugin.json": claude.get("version"),
    "codex plugin.json": codex.get("version"),
    "copilot manifest.json": copilot_manifest.get("version"),
}
m = re.search(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
versions["CHANGELOG top"] = m.group(1) if m else None
if len(set(versions.values())) != 1:
    err(f"version mismatch: {versions}")
if not re.fullmatch(r"\d+\.\d+\.\d+", str(versions["claude plugin.json"])):
    err("version is not semver")
for name, data in (("claude", claude), ("codex", codex)):
    if data.get("name") != "innovatsioonihanke-agent":
        err(f"{name} plugin name mismatch")
if (market.get("plugins") or [{}])[0].get("name") != claude.get("name"):
    err("marketplace plugin name != plugin.json name")
zname = f"copilot/EIS-innovatsioonihanke-agent-pohiversioon-v{versions['claude plugin.json']}.zip"
zpath = ROOT / zname
if not zpath.exists():
    err(f"missing Copilot zip {zname}")
else:
    sums = (ROOT / "SHA256SUMS").read_text(encoding="utf-8")
    if hashlib.sha256(zpath.read_bytes()).hexdigest() not in sums:
        err("SHA256SUMS does not match Copilot zip")
    with zipfile.ZipFile(zpath) as z:
        zm = json.loads(z.read("manifest.json"))
        if zm.get("version") != versions["claude plugin.json"]:
            err("zip manifest version mismatch")
        zskills = {n.split("/")[1] for n in z.namelist() if n.startswith("skills/") and n.endswith("SKILL.md")}
        if zskills != EXPECTED_SKILLS - {"innovatsioonihanke-peajuhis"}:
            err(f"zip skills unexpected: {sorted(zskills)}")

# 1b. personal skill zips
oskused = sorted((ROOT / "copilot/oskused").glob("*.zip"))
if len(oskused) != 6:
    err(f"copilot/oskused: expected 6 zips, found {len(oskused)}")
for zp in oskused:
    with zipfile.ZipFile(zp) as z:
        if z.namelist() != ["SKILL.md"]:
            err(f"{zp.name}: must contain exactly SKILL.md at root, got {z.namelist()}")
    if hashlib.sha256(zp.read_bytes()).hexdigest() not in (ROOT / "SHA256SUMS").read_text(encoding="utf-8"):
        err(f"SHA256SUMS missing {zp.name}")

# 2. skills
found = {p.name for p in SKILLS.iterdir() if p.is_dir()}
if found != EXPECTED_SKILLS:
    err(f"skill set mismatch: missing {sorted(EXPECTED_SKILLS - found)}, extra {sorted(found - EXPECTED_SKILLS)}")
for d in sorted(SKILLS.iterdir()):
    if not d.is_dir():
        continue
    sk = d / "SKILL.md"
    if not sk.exists():
        err(f"{d.name}: SKILL.md missing")
        continue
    fm = frontmatter(sk.read_text(encoding="utf-8"))
    if not fm or fm.get("name") != d.name:
        err(f"{d.name}: frontmatter name does not match folder")
    elif not fm.get("description"):
        err(f"{d.name}: description missing")
    y = d / "agents" / "openai.yaml"
    if not y.exists():
        err(f"{d.name}: agents/openai.yaml missing")
    else:
        t = y.read_text(encoding="utf-8")
        if f"${d.name}" not in t:
            err(f"{d.name}: openai.yaml default_prompt lacks ${d.name}")
        for k in ("display_name", "short_description", "default_prompt"):
            if k + ":" not in t:
                err(f"{d.name}: openai.yaml missing {k}")
    if d.name != "innovatsioonihanke-peajuhis" and (ROOT / "copilot/source/skills" / d.name / "SKILL.md").read_bytes() != sk.read_bytes().split(b"\n\n## Vastuse l\xc3\xb5pp (kehtib alati)")[0] + (b"\n" if not (ROOT / "copilot/source/skills" / d.name / "SKILL.md").read_bytes().endswith(b"\n\n") else b""):
        err(f"{d.name}: differs from copilot/source copy")

# 3. no Custom GPT variant (dropped 08.12: plugins via marketplace URL)
if (ROOT / "chatgpt/custom-gpt-instructions.txt").exists():
    err("custom-gpt-instructions.txt should not exist")

# 4. privacy scan
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}")
SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|api[_-]?key\s*[:=]\s*\S{12,})", re.I)
PATHS = re.compile(r"(/Users/|/Volumes/|kasulik-ai-vault|\.claude/|1-Projects/)")
TEXT = {".md", ".json", ".yaml", ".yml", ".txt", ".py", ".sh", ""}
for p in ROOT.rglob("*"):
    if not p.is_file() or ".git" in p.parts or p.name in {"LICENSE"} or p == Path(__file__).resolve():
        continue
    if p.suffix not in TEXT:
        continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    rel = p.relative_to(ROOT)
    for rx, what in ((EMAIL, "email"), (SECRET, "secret"), (PATHS, "internal path")):
        mm = rx.search(t)
        if mm and not (rx is EMAIL and mm.group(0).endswith("@example.com")):
            if p.name == "AGENTS.md" and what == "internal path":
                continue
            err(f"{rel}: {what} found")

if errors:
    print("FAIL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"OK: version {versions['claude plugin.json']}, {len(found)} skills, manifests consistent, privacy scan clean")
