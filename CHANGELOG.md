# Muudatuste logi

Versioonid järgivad semantilist versioonimist. Kõik platvormid (Claude, OpenAI, Copilot) kannavad sama versiooninumbrit.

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
