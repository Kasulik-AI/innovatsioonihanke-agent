#!/usr/bin/env bash
# Six-skill (7 incl. peajuhis) launch check. Needs a signed-in Claude Code.
# Uses a throwaway CLAUDE_CONFIG_DIR; run `claude /login` once with it set.
set -u
D="${1:-/tmp/innohange-launch}"; mkdir -p "$D/cfg"
export CLAUDE_CONFIG_DIR="$D/cfg"
claude plugin marketplace add "$(cd "$(dirname "$0")/.." && pwd)" >/dev/null
claude plugin install innovatsioonihanke-agent@innovatsioonihanke-agent >/dev/null
run() { # skill prompt
  timeout 120 claude -p --model haiku --output-format stream-json --verbose "$2" > "$D/$1.jsonl" 2>&1
  hit=n; grep -q "\"name\":\"Skill\".*$1" "$D/$1.jsonl" && hit=y
  end=n; grep -q 'Järgmine samm: kas' "$D/$1.jsonl" && end=y
  echo "$1 triggered=$hit contract=$end"
}
run innovatsioonihanke-peajuhis "Valmistan ette innovatsioonihanget ja ei tea, kust alustada. Aita."
run probleemi-sonastamine "Meie linnal on vaja äppi prügikastide täituvuse jälgimiseks. Aita probleem sõnastada."
run turu-ja-pakkujate-kaardistus "Kes pakub lahendusi nutikate prügikastide täituvuse jälgimiseks? Tee turuülevaade."
run turu-uuringu-lahteulesanne "Koosta turu-uuringu lähteülesanne ja kutse turuosalistele infopäevaks."
run innovatsioonihanke-riskid "Tee meie innovatsioonihanke riskide tabel."
run turu-uuringu-koondprotokoll "Mul on infopäeva märkmed kolmelt pakkujalt, tee koondprotokoll."
run probleemipohine-hanke-alusdokument "Koosta meie probleemi põhjal tehnilise kirjelduse alus."
