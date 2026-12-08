# Copiloti isiklikud oskused

Kuus iseseisvat oskust Microsoft 365 Copilotile. Iga oskus on üks töövoog ja sisaldab ühised reeglid (roll, põhimõtted, vastuse kuju, tähised, Kontroll) endas, nii et ühte oskust saab kasutada ka ilma teisteta.

## Kellele

Ainult Microsoft Copilot Premium kasutajatele, mitte Basic. Täisagenti administraatori kaudu vaata [../README.md](../README.md).

## Paigaldus

1. Ava Copilot Chat.
2. Agents, More agents, rippmenüü nupu Add kõrval, Upload skill.
3. Lae üles ZIP selles kaustas. ZIP-is on `SKILL.md` juurkaustas. Korda iga oskuse jaoks, mida tahad.

Allikas: learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/build-copilot-chat-skills.

## Oskused

| Töövoog | ZIP |
|---|---|
| 1. Probleemi sõnastamine | `probleemi-sonastamine-v0.9.1.zip` |
| 2. Turu ja lahenduste kaardistus | `turu-ja-pakkujate-kaardistus-v0.9.1.zip` |
| 3. Turu-uuringu lähteülesanne | `turu-uuringu-lahteulesanne-v0.9.1.zip` |
| 4. Riskid | `innovatsioonihanke-riskid-v0.9.1.zip` |
| 5. Turu-uuringu koondprotokoll | `turu-uuringu-koondprotokoll-v0.9.1.zip` |
| 6. Probleemipõhine hanke alusdokument | `probleemipohine-hanke-alusdokument-v0.9.1.zip` |

Alusta oskusega `probleemi-sonastamine`. Järgmised töövood kasutavad sama juhtumi kinnitatud väljundeid.

## Ehitus

Oskused on ehitatud kaustast `plugins/innovatsioonihanke-agent/skills/` skriptiga `build.py`: `python3 copilot/oskused/build.py`. Ära muuda siin olevaid `SKILL.md` faile käsitsi, muuda allikat ja ehita uuesti.
