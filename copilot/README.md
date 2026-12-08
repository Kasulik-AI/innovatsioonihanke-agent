# Microsoft 365 Copilot

Kaust sisaldab Copiloti deklaratiivse agendi põhiversiooni v0.9.1.

- `EIS-innovatsioonihanke-agent-pohiversioon-v0.9.1.zip`: valmis paigalduspakett (kontrollsumma failis `../SHA256SUMS`).
- `source/`: ZIP-i lahtipakitud sisu (`manifest.json`, `declarativeAgent.json`, kuus oskust, ikoonid).

## Paigaldus (IT-administraator)

1. Ava admin.cloud.microsoft ja mine jaotisse Agents.
2. Vali Upload (uue agendi lisamine) või Update (olemasoleva uuendamine) ning lae üles ZIP-fail.
3. Määra kasutajad või grupid, kellele agent kättesaadavaks tehakse.

Paigaldus ei nõua uusi õiguseid ega ühendusi väliste süsteemidega. Agent kasutab Copilot Chati veebiotsingut ja koodikeskkonda (failide loomiseks), mis peavad asutuses lubatud olema. Kui see versioon asutuses ei tööta (nt Microsoft Purview Information Barriers), kasuta varuversiooni.

`source/skills/` on identne kataloogiga `plugins/innovatsioonihanke-agent/skills/`, välja arvatud `innovatsioonihanke-peajuhis` ja `agents/openai.yaml` failid: Copiloti agendis kannab peajuhise rolli `declarativeAgent.json` väli `instructions`.
