# Muudatuste logi

Versioonid järgivad semantilist versioonimist. Kõik platvormid (Claude, OpenAI, Copilot) kannavad sama versiooninumbrit.

## 0.9.1

- Esimene mitmeplatvormiline pakett. Sisu põhineb Copiloti agendi põhiversioonil v0.9.1 (sama juhised ja kuus töövoo-oskust).
- Claude'i plugin (Claude Code, Cowork, Claude Chat) ja Codexi/ChatGPT Worki plugin samas repos; iga oskuse juures `agents/openai.yaml`.
- Uus oskus `innovatsioonihanke-peajuhis`: Copiloti agendi juhised oskusena (töövoogude järjekord, vastuse kuju, tähised, Kontroll, failid, veebiotsing). Copilot-spetsiifilised tööriistanimed (CodeInterpreter, WebSearch) asendatud hosti failitööriistade ja veebiotsinguga; sisu ei muudetud.
- `copilot/`: v0.9.1 ZIP, lähtekood ja paigaldusmärkus.
- `chatgpt/`: kasutusjuhend ChatGPT-le ja Codexile, paigaldus plugina turuplatsi URL-iga.
- `scripts/validate.py` ja CI töövoog.
