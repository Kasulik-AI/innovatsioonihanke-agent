# ChatGPT ja Codex

Paigaldus käib plugina turuplatsi (marketplace) kaudu, nagu Claude'is. Sama repo teenindab mõlemat.

## 1. ChatGPT (plugin)

GitHubi turuplatsi impordib tööruumi administraator. Üksikkasutajale dokumentatsioon URL-teed ei näita.

1. Administraator: Admin Console, Plugins, Add, Import marketplace, allikaks repo URL `https://github.com/Kasulik-AI/innovatsioonihanke-agent`.
2. Kasutaja: paigalda plugin `innovatsioonihanke-agent` jaotisest Plugins, oma tööruumi vahekaardilt. Kontrolli, et seitse oskust on lubatud.
3. Alusta lausega „Aita mul innovatsioonihanke probleem sõnastada“ või `Use $innovatsioonihanke-peajuhis to start a new innovation procurement case.`

Allikas: learn.chatgpt.com/docs/enterprise/plugin-management.

Failide loomiseks (DOCX, XLSX) ja veebiotsinguks peavad vastavad tööriistad olema tööruumis lubatud. Kui pole, annab oskus sisu vestluses ja märgib faktid `[kontrollimata]`.

## 2. Codex CLI (plugin)

1. `codex plugin marketplace add https://github.com/Kasulik-AI/innovatsioonihanke-agent`
2. Paigalda plugin `innovatsioonihanke-agent`.
3. Alusta käsuga `Use $innovatsioonihanke-peajuhis to start a new innovation procurement case.` Töövoo-oskused käivituvad nime või sisu järgi (`$probleemi-sonastamine` jne).

Conversation starters: võta failist `copilot/source/declarativeAgent.json` (`conversation_starters`).
