# Muudatuste logi

Versioonid järgivad semantilist versioonimist. Kõik platvormid (Claude, OpenAI, Copilot) kannavad sama versiooninumbrit.

## 1.0.0 (17.12.2026)

Esimene täisversioon. Muudatused põhinevad pilootasutuste testimise tagasisidel. Uusi EIS-i, RHS-i ega Euroopa Komisjoni väiteid ei lisatud.

- 6. töövoo uus nimi on **„Tehnilise kirjelduse alus“** (oli „Probleemipõhine hanke alusdokument“). Tulemus annab vajaduse suuna ja funktsionaalse tehnilise kirjelduse, mis jätab ruumi uuenduslikele pakkumustele. Agent ei nimeta seda hanke alusdokumendiks ega alusdokumentide mustandiks. Oskuse tehniline nimi `probleemipohine-hanke-alusdokument` jääb samaks, et paigaldused ja lingid ei katkeks.
- Turu ja lahenduste kaardistus (2) loeb enne otsingut vestluse läbi ja küsib ainult puuduvat: eelarve või ulatus, maht või kasutajad, nõuded (0–3 lühikest küsimust). Kui kõik on teada, ei küsi agent midagi, kirjutab rea „Eeldused/teada: …“ ja otsib. Kui kasutaja ei vasta või ütleb „edasi“, kirjutab agent eeldused välja ja jätkab. Sama reegel on Copiloti põhijuhistes. Probleemi sõnastamise (1) küsimused jäävad samaks.
- Fookus: kirjeldused ja juhised ütlevad, et agent toetab eelkõige turu-uuringut ja pakkujate kaardistust enne probleemipõhist kirjeldust. Töövood ja nende järjekord on samad.
- Turu-uuringu koondprotokoll (5) on vaikimisi lühivorm, umbes üks ekraanitäis. Selles on leiud vastaja kaupa, lahkarvamused, puuduv teave, tehnilise kirjelduse alusesse minev teave ja otsustuspunktid. Täisprotokoll üheksa jaotisega tuleb palvel või failina. Lühivorm ütleb, mis on täisversioonis lisaks.
- Copilot: põhiversiooni ZIP ja kuus isiklikku oskust on ehitatud uuesti versioonina 1.0.0. Vestlusalgataja „Hanke alusdokument“ asendati algatajaga „Tehnilise kirjelduse alus“. Põhijuhised on 6 493 märki (piir 8 000).
- Uuendamine 0.9.x pealt: Copiloti agendi uus ZIP ja kuus isiklikku oskust tuleb uuesti paigaldada (vt `copilot/README.md` ja `copilot/oskused/README.md`).

## 0.9.2 (10.12.2026)

Oskuste kvaliteedivoor. Testitud 31 stsenaariumi ja 258 kontrolliga (sh Copiloti plugina viimistlemise testlaused): kontrollide täitmine 87,6% → 96,1%, pimevõrdluses eelistati uue versiooni vastust v0.9.1-le 71% juhtudest. Uusi EIS-i, RHS-i ega Euroopa Komisjoni väiteid ei lisatud, kõik viited ja URL-id on samad mis v0.9.1-s.

- Peajuhis: plokk "Iga vastus" (päis, sina-vorm, pikkuse piir, kuni 3 küsimust, Kontroll, täpselt üks "Järgmine samm", riskid kujul hinnang ja alus).
- Probleemi sõnastamine: "Mis edasi?" ei ole kinnitus, agent ootab selget nõusolekut.
- Turu ja lahenduste kaardistus: iga tabelirida on kas "sõltumatult kinnitatud: allikas" või [kontrollimata].
- Turu-uuringu lähteülesanne: ajakava näitab ainult järjekorda, kestused [hankija määrab].
- Riskid: igal riskil on ennetav samm.
- Koondprotokoll: väited seotud vastajaga.
- Hanke alusdokument: juristi kontrolli märked.
- Copilot: põhiversiooni ZIP ja kuus isiklikku oskust ehitatud uuesti versioonina 0.9.2.

## 0.9.1 ChatGPT paigaldus (09.12.2026)

- ChatGPT soovitatud tee on nüüd töölauarakenduse Add marketplace (kasutaja lisab ise). Admini import ja ZIP jäävad varuteeks.

## 0.9.1 ChatGPT manifest (09.12.2026)

- `.codex-plugin/plugin.json`: lisatud `interface.capabilities` (ChatGPT plugina ZIP-i import nõuab stringide loendit), lühem `shortDescription`, eestikeelsed avalaused, ikoon ja logo (`assets/`), repo aadress õige kirjapildiga.

## 0.9.1 dokumentatsioon (09.12.2026)

- Paigaldusteed parandatud ametlike juhendite järgi: Claude (claude.ai Customize, Plugins, Add marketplace ja Claude Code), ChatGPT (turuplatsi impordib tööruumi administraator), Codex CLI (täis-URL), Copilot (kaks teed). Repo on avalik, aegunud märkused eemaldatud.
- Copiloti isiklikud oskused: kuus iseseisvat oskust (ZIP ja SKILL.md) kaustas `copilot/oskused/`, ainult Copilot Premium. Ehitab `copilot/oskused/build.py` kaustast `plugins/`.
- Versioon jääb 0.9.1, kaustas `plugins/` sisu ei muudetud.

## 0.9.1

- Esimene mitmeplatvormiline pakett. Sisu põhineb Copiloti agendi põhiversioonil v0.9.1 (sama juhised ja kuus töövoo-oskust).
- Claude'i plugin (Claude Code, Cowork, Claude Chat) ja Codexi/ChatGPT Worki plugin samas repos; iga oskuse juures `agents/openai.yaml`.
- Uus oskus `innovatsioonihanke-peajuhis`: Copiloti agendi juhised oskusena (töövoogude järjekord, vastuse kuju, tähised, Kontroll, failid, veebiotsing). Copilot-spetsiifilised tööriistanimed (CodeInterpreter, WebSearch) asendatud hosti failitööriistade ja veebiotsinguga; sisu ei muudetud.
- `copilot/`: v0.9.1 ZIP, lähtekood ja paigaldusmärkus.
- `chatgpt/`: kasutusjuhend ChatGPT-le ja Codexile, paigaldus plugina turuplatsi URL-iga.
- `scripts/validate.py` ja CI töövoog.
