# Microsoft 365 Copilot

Kaust sisaldab Copiloti deklaratiivse agendi põhiversiooni v2.0.0.

- `EIS-innovatsioonihanke-agent-pohiversioon-v2.0.0.zip`: valmis paigalduspakett (kontrollsumma failis `../SHA256SUMS`).
- `oskused/`: kuus iseseisvat isiklikku oskust (ZIP ja SKILL.md), vt [oskused/README.md](oskused/README.md).
- `source/`: ZIP-i lahtipakitud sisu (`manifest.json`, `declarativeAgent.json`, kuus oskust, ikoonid).

## Paigaldus kahel viisil

**Isiklikud oskused** (ainult Microsoft Copilot Premium): vt [oskused/README.md](oskused/README.md).

**Täisagent administraatori kaudu:**


1. Ava admin.cloud.microsoft ja mine jaotisse Agents.
2. Vali Upload (uue agendi lisamine) või Update (olemasoleva uuendamine) ning lae üles ZIP-fail.
3. Määra kasutajad või grupid, kellele agent kättesaadavaks tehakse.

Paigaldus ei nõua uusi õiguseid ega ühendusi väliste süsteemidega. Agent kasutab Copilot Chati veebiotsingut ja koodikeskkonda (failide loomiseks), mis peavad asutuses lubatud olema. Kui see versioon asutuses ei tööta (nt Microsoft Purview Information Barriers), kasuta varuversiooni.

`source/skills/` on identne kataloogiga `plugins/innovatsioonihanke-agent/skills/`, välja arvatud `innovatsioonihanke-peajuhis` ja `agents/openai.yaml` failid: Copiloti agendis kannab peajuhise rolli `declarativeAgent.json` väli `instructions`.
