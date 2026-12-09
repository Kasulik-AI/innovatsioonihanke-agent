# ChatGPT ja Codex

Paigaldus käib plugina turuplatsi (marketplace) kaudu, nagu Claude'is. Sama repo teenindab mõlemat.

## 1. ChatGPT töölauarakendus (soovitatud)

Turuplats on soovitatud tee, sest plugina uued versioonid tulevad samast allikast.

1. Ava ChatGPT töölauarakendus, **Plugins**, vahekaart **Marketplace**, **Add marketplace**.
2. Allikaks sisesta `Kasulik-AI/innovatsioonihanke-agent` (või `https://github.com/Kasulik-AI/innovatsioonihanke-agent`).
3. Vali turuplats **Innovatsioonihanke AI-agent** ja paigalda plugin `innovatsioonihanke-agent`. Kontrolli, et seitse oskust on lubatud.
4. Alusta uues vestluses lausega „Aita mul innovatsioonihanke probleem sõnastada“.

Uue versiooni saad turuplatsi vaatest (**Upgrade**).

## 2. Kogu tööruum (administraator)

1. Admin, Plugins, Add, Import marketplace, allikaks `https://github.com/Kasulik-AI/innovatsioonihanke-agent`.
2. ChatGPT sünkroonib imporditud turuplatsi iga päev, seega jõuavad uuendused kõigini ise.
3. Kasutaja paigaldab plugina jaotisest Plugins, oma tööruumi vahekaardilt.

Allikad: developers.openai.com/plugins/build/plugins, learn.chatgpt.com/docs/enterprise/plugin-management.

## 3. ZIP-fail (varuplaan)

Kui turuplatsi lisada ei saa, laadi plugin ZIP-ina (Plugins, Add plugin). ZIP-i ehitab repo juurkaustast `plugins/innovatsioonihanke-agent`. Uuendused tuleb siis käsitsi uuesti laadida.

Failide loomiseks (DOCX, XLSX) ja veebiotsinguks peavad vastavad tööriistad olema tööruumis lubatud. Kui pole, annab oskus sisu vestluses ja märgib faktid `[kontrollimata]`.

## 4. Codex CLI (plugin)

1. `codex plugin marketplace add https://github.com/Kasulik-AI/innovatsioonihanke-agent`
2. Paigalda plugin `innovatsioonihanke-agent`.
3. Alusta käsuga `Use $innovatsioonihanke-peajuhis to start a new innovation procurement case.` Töövoo-oskused käivituvad nime või sisu järgi (`$probleemi-sonastamine` jne).

Conversation starters: võta failist `copilot/source/declarativeAgent.json` (`conversation_starters`).
