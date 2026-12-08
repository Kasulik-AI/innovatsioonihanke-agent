# ChatGPT ja Codex

Paigaldus käib plugina turuplatsi (marketplace) URL-i kaudu, nagu Claude'is. Sama repo teenindab mõlemat.

## 1. ChatGPT (plugin)

1. Ava ChatGPT-s pluginate seaded ja lisa turuplats URL-iga `https://github.com/kasulik-ai/innovatsioonihanke-agent` (link tuleb beetakutsega, kuni repo on privaatne).
2. Paigalda plugin `innovatsioonihanke-agent` ja kontrolli, et seitse oskust on lubatud.
3. Alusta lausega „Aita mul innovatsioonihanke probleem sõnastada“ või `Use $innovatsioonihanke-peajuhis to start a new innovation procurement case.`

Failide loomiseks (DOCX, XLSX) ja veebiotsinguks peavad vastavad tööriistad olema tööruumis lubatud. Kui pole, annab oskus sisu vestluses ja märgib faktid `[kontrollimata]`.

## 2. Codex (plugin)

1. `codex plugin marketplace add kasulik-ai/innovatsioonihanke-agent` (kuni repo on avalik: kohaliku kausta tee).
2. Paigalda plugin `innovatsioonihanke-agent`.
3. Alusta käsuga `Use $innovatsioonihanke-peajuhis to start a new innovation procurement case.` Töövoo-oskused käivituvad nime või sisu järgi (`$probleemi-sonastamine` jne).

Conversation starters: võta failist `copilot/source/declarativeAgent.json` (`conversation_starters`).
