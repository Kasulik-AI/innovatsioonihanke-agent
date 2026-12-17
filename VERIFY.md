# VERIFY (v1.0.0, 17.12.2026)

Only checks actually run for this release are listed. Older notes (Codex format, launch check) are in git history.

## Validators (run 17.12.2026)
- `python3 scripts/validate.py`: OK (version 1.0.0 in all manifests and CHANGELOG, 7 skills, Copilot ZIP and 6 personal-skill ZIPs present and in SHA256SUMS, plugin and Copilot skill texts in sync, privacy scan clean).
- `claude plugin validate .` and `claude plugin validate plugins/innovatsioonihanke-agent`: passed.
- `shasum -a 256 -c SHA256SUMS`: 7/7 OK.
- ChatGPT/Codex manifest check (`.codex-plugin/plugin.json` interface limits, skills): ok, no errors.

## Copilot package
- `copilot/EIS-innovatsioonihanke-agent-pohiversioon-v1.0.0.zip` built from `copilot/source` with the deterministic packer (stamp 2026-12-17); unzipped content is identical to `copilot/source`.
- `manifest.json` validated against Teams schema v1.30 and `declarativeAgent.json` against declarative agent schema v1.9: 0 errors.
- Main instructions: 6 493 characters, 6 842 bytes (limit 8 000; 5 000 target not met, as in 0.9.x).
- Manifest id, declarative agent id, capabilities (WebSearch, CodeInterpreter) and the six skill folders are unchanged.

## Behaviour eval (Claude Code `claude -p --plugin-dir`, Sonnet, no web search, no file tools)
37 cases and 345 checks: code checks plus one judge per case. Both versions ran on the same eval set. The full set ran once per version; flipped cases and the new behaviours were rerun.

| Checks | v0.9.2 | v1.0.0 |
|---|---|---|
| All | 292/345 (84.6 %) | 323/345 (93.6 %) |
| Unchanged cases (152) | 145 | 142 |
| Cases changed for 1.0.0 (119) | 97 | 111 |
| New 1.0.0 cases (73) | 49 | 69 |

- **Unchanged cases.** Four cases flipped in the full run. Each was rerun twice on both versions: v0.9.2 62/70, v1.0.0 62/70. The 145 → 142 single-run gap reads as run-to-run noise.
- **Final build, 3 runs each.** Results are supported, not verified:
  - **P2, requirements given before workflow 1 → 2:** no re-asked budget, users or requirements, no "most important requirement" question, and the "Eeldused/teada" line present in all 3 runs (code checks 3/3). In 2 of the 3 runs the judge flagged the table's "Lahtine küsimus" column as a question to the user.
  - **N1, nothing given:** questions before the search in all 3 runs.
  - **w2-it-juht-xtee, requirements given:** now asks only budget and volume.
  - **Assumptions stated:** 3/3.
  - **Workflow 6 never called "alusdokumentide mustand":** 3/3.
  - **Short protocol by default:** 3/3.
- **Codex CLI (`codex exec`, non-interactive, 3 runs of T2 "Leia, kes pakub e-allkirjastamise lahendusi Eestis ja Euroopas."):** the prompt gives no budget, volume or requirements, so asking was expected. Codex searched at once in all 3 runs and loaded the skill in only 1. This reflects the non-interactive `exec` mode, and the skill text cannot fix it. Interactive Codex and ChatGPT were not tested.
- **Known misses:** the full protocol on request can add retention or approver text that the notes did not contain (template).

## Not run for 1.0.0
- `scripts/launch-check.sh` (needs a signed-in throwaway config).
- Codex install smoke test.
- Real chats in Claude, ChatGPT and Microsoft Copilot.
