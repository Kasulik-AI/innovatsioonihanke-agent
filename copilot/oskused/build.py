#!/usr/bin/env python3
"""Ehitab plugina v0.9.1 oskustest iseseisvad Copiloti isiklikud oskused (SKILL.md + ZIP, SKILL.md juurkaustas).

Kasutus: python3 copilot/oskused/build.py [repo_tee]
Allikas: plugins/innovatsioonihanke-agent/skills/*. Väljund: see kaust (SKILL.md kaustad ja ZIP-id).
"""
import hashlib, json, re, subprocess, sys, zipfile
from pathlib import Path

REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
SRC = REPO / "plugins/innovatsioonihanke-agent/skills"
OUT = Path(__file__).resolve().parent
VERSION = "0.9.1"

WORKFLOWS = [  # (kaust, number, nimi, vajab veebiotsingut)
    ("probleemi-sonastamine", 1, "Probleemi sõnastamine", False),
    ("turu-ja-pakkujate-kaardistus", 2, "Turu ja lahenduste kaardistus", True),
    ("turu-uuringu-lahteulesanne", 3, "Turu-uuringu lähteülesanne", True),
    ("innovatsioonihanke-riskid", 4, "Riskid", True),
    ("turu-uuringu-koondprotokoll", 5, "Turu-uuringu koondprotokoll", False),
    ("probleemipohine-hanke-alusdokument", 6, "Probleemipõhine hanke alusdokument", True),
]

pj = (SRC / "innovatsioonihanke-peajuhis/SKILL.md").read_text()


def sec(name):
    m = re.search(r"^## " + re.escape(name) + r"\n(.*?)(?=^## |\Z)", pj, re.S | re.M)
    if not m:
        raise SystemExit(f"peajuhisest puudub jaotis {name}")
    return m.group(1).strip()


def common(num, web):
    pohi = re.sub(
        r"\n5\. \*\*Juhtumid eraldi\.\*\*.*",
        "\n5. **Juhtumid eraldi.** Järgmine töövoog kasutab sama juhtumi kinnitatud väljundeid; uus juhtum algab puhtalt; kahtlusel küsi.",
        sec("Põhimõtted"),
    )
    others = "; ".join(f"{n} {name}" for _, n, name, _ in WORKFLOWS if n != num)
    parts = [
        f"## Ühised reeglid (peajuhise v{VERSION} väljavõte)",
        f"See on iseseisev oskus, töövoog {num}. Teised töövood on eraldi oskused: {others}. "
        "Kui kasutaja tahab teist töövoogu ja see oskus pole saadaval, nimeta etapp tavasõnadega ja tee töö selle kirjelduse järgi.",
        "### Roll ja piirid\n" + sec("Roll ja piirid"),
        "### Põhimõtted\n" + pohi,
        "### Vastuse kuju\n" + sec("Vastuse kuju") + "\nTöövoo esimene vastus algab nime ja numbriga. Kirjuta kasutajaga sina-vormis.",
        "### Tähised\n" + sec("Tähised"),
        "### Kontroll\n" + sec("Kontroll"),
        "### Failid\n" + sec("Failid"),
    ]
    if web:
        parts.append("### Veebiotsing\n" + sec("Veebiotsing"))
    parts.append("### Andmed ja piirid\n" + sec("Andmed ja piirid"))
    return "\n\n".join(parts) + "\n"


def build(folder, num, name, web):
    text = (SRC / folder / "SKILL.md").read_text()
    _, fm, body = text.split("---", 2)
    desc = re.search(r"^description:\s*(.*)$", fm, re.M).group(1).strip()
    desc = f"EIS-i Innovatsioonihanke AI-agendi töövoog {num}, isiklik oskus v{VERSION}. " + desc
    body = re.sub(r"\n## Vastuse lõpp \(kehtib alati\)\n.*?(?=\n## |\Z)", "", body, flags=re.S)
    body = re.sub(r"on peajuhises;", "on allpool jaotises „Ühised reeglid“;", body)
    body = body.replace("peajuhise Kontroll", "Kontroll (vt „Ühised reeglid“)")
    body = body.replace("(peajuhise „Failid“)", "(„Ühised reeglid“, „Failid“)")
    body = body.replace("peajuhise ", "ühiste reeglite ").replace("peajuhises", "jaotises „Ühised reeglid“")
    out = f"---\nname: {folder}\ndescription: {desc}\n---\n" + body.rstrip() + "\n\n" + common(num, web)
    d = OUT / folder
    d.mkdir(exist_ok=True)
    (d / "SKILL.md").write_text(out)
    z = OUT / f"{folder}-v{VERSION}.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(zipfile.ZipInfo("SKILL.md", date_time=(2026, 12, 9, 0, 0, 0)), out)
    left = [l for l in out.splitlines() if "peajuhis" in l.lower() and "väljavõte" not in l]
    return {
        "skill": folder, "workflow": num, "bytes": len(out.encode()), "description_chars": len(desc),
        "zip": z.name, "sha256": hashlib.sha256(z.read_bytes()).hexdigest()[:16], "dangling_peajuhis": left,
    }


if __name__ == "__main__":
    commit = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    report = {"source_commit": commit, "version": VERSION, "skills": [build(*w) for w in WORKFLOWS]}
    print(json.dumps(report, ensure_ascii=False, indent=2))
