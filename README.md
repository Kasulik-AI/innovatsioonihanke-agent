# Innovatsioonihanke AI-agent

Avatud (Apache-2.0) oskuste pakett, mis aitab avaliku sektori spetsialistil ette valmistada innovatsioonihanget. Eelkõige toetab see turu-uuringut ja pakkujate kaardistust enne probleemipõhist kirjeldust: probleemi sõnastamisest turu-uuringu ja riskideni ning tehnilise kirjelduse aluseni, mis annab vajaduse suuna ja jätab ruumi uuenduslikele pakkumustele. Agent koostab mustandeid, otsused teeb hankija, õigusküsimused kinnitab jurist.

Üks sisu, kolm paigaldusviisi. Praegune versioon: **1.0.0**.

## Kellele

Hankijatele ja hankespetsialistidele asutustes, kes tahavad kasutada AI-assistenti hanke ettevalmistuses ja kellel on juurdepääs vähemalt ühele: Claude, ChatGPT/Codex või Microsoft 365 Copilot.

## Mis sees on

Seitse oskust (`plugins/innovatsioonihanke-agent/skills/`):

| Oskus | Töö |
|---|---|
| `innovatsioonihanke-peajuhis` | töövoogude järjekord, vastuse kuju, tähised, Kontrolli plokk |
| `probleemi-sonastamine` | 1. probleem ilma etteantud lahenduseta |
| `turu-ja-pakkujate-kaardistus` | 2. 2–3 täpsustavat küsimust, siis allikapõhine turukaardistus riikide kaupa |
| `turu-uuringu-lahteulesanne` | 3. lähteülesanne ja lühike küsimustik |
| `innovatsioonihanke-riskid` | 4. tõendipõhine riskide tabel |
| `turu-uuringu-koondprotokoll` | 5. tegelike vastuste koondamine (vaikimisi lühivorm, täisprotokoll palvel) |
| `probleemipohine-hanke-alusdokument` | 6. tehnilise kirjelduse alus: vajaduse suund ja funktsionaalne kirjeldus |

Põhireeglid: ei leiuta nimesid, hindu ega turuosaliste vastuseid; puuduv info märgitakse `[hankija määrab]`, `[kontrollimata]` või `[täitmata]`; õigusväited kannavad rida „Kes kinnitab:“; iga tulemuse järel on lühike Kontroll.

## Paigaldus

Repo on avalik: `Kasulik-AI/innovatsioonihanke-agent`.

### Claude

- **claude.ai** (kõik plaanid): Customize, Plugins (claude.ai/customize/plugins), Add, Add marketplace ja sisesta `Kasulik-AI/innovatsioonihanke-agent`. Seejärel paigalda plugin `innovatsioonihanke-agent`.
- **Claude Code:**
  1. `claude plugin marketplace add Kasulik-AI/innovatsioonihanke-agent`
  2. `claude plugin install innovatsioonihanke-agent@innovatsioonihanke-agent`
- Kontrolli, et seitse oskust on nimekirjas, ja alusta lausega „Aita mul innovatsioonihanke probleem sõnastada“.

### OpenAI (ChatGPT, Codex)

- **ChatGPT töölauarakendus (soovitatud):** Plugins, Marketplace, Add marketplace, allikaks `Kasulik-AI/innovatsioonihanke-agent`. Seejärel paigalda plugin. Turuplatsi kaudu jõuavad uued versioonid sinuni samast allikast.
- **Kogu tööruum:** administraator impordib sama repo (Admin, Plugins, Import marketplace). ChatGPT sünkroonib seda iga päev.
- **Codex CLI:** `codex plugin marketplace add https://github.com/Kasulik-AI/innovatsioonihanke-agent`
- Alusta: `Use $innovatsioonihanke-peajuhis to start a new innovation procurement case.` Üksikasjad: [chatgpt/README.md](chatgpt/README.md).

### Microsoft 365 Copilot

Kaks teed:

1. **Isiklikud oskused** (ainult Microsoft Copilot Premium, mitte Basic): Copilot Chatis Agents, More agents, rippmenüü nupu Add kõrval, Upload skill. Lae üles ZIP kaustast [copilot/oskused/](copilot/oskused/). Alusta oskusega `probleemi-sonastamine`.
2. **Täisagent administraatori kaudu:** IT-administraator laeb admin.cloud.microsoft jaotises Agents üles ZIP-i kaustast `copilot/`, määrab kasutajad või grupid. Kasutaja leiab agendi Copilot Chati agentide loendist.

Üksikasjad: [copilot/README.md](copilot/README.md).

## Versioonimine

Semantiline versioon (`MAJOR.MINOR.PATCH`), üks number kõigile platvormidele; muudatused on failis [CHANGELOG.md](CHANGELOG.md). Uuendamine: `claude plugin marketplace update innovatsioonihanke-agent`. Tagasipööramine: paigalda eelmine git-tag. ZIP-i kontrollsumma: [SHA256SUMS](SHA256SUMS).

Kontroll enne väljalaset: `python3 scripts/validate.py`.

## Piirangud

- Agent on tehisintellekt ja võib eksida; kontrolli allikaid ja kuupäevi. Ära kleebi konfidentsiaalset ega isikuandmeid.
- Platvormide avalikesse kataloogidesse vastuvõtmist ei garanteerita.
- Sisu on eestikeelne.

## Litsents

Apache-2.0, vt [LICENSE](LICENSE) ja [NOTICE](NOTICE).
