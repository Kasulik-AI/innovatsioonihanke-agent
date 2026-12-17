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
- Main instructions: 6 423 characters, 6 765 bytes (limit 8 000; 5 000 target not met, as in 0.9.x).
- Manifest id, declarative agent id, capabilities (WebSearch, CodeInterpreter) and the six skill folders are unchanged.

## Behaviour eval (Claude Code `claude -p --plugin-dir`, Sonnet, no web search, no file tools; one run per config, flips rerun)
36 cases, 335 checks (code checks + one blind judge per case). Same eval set for both versions.

| Checks | v0.9.2 | v1.0.0 |
|---|---|---|
| All | 285/335 (85.1 %) | 314/335 (93.7 %) |
| Unchanged cases (152) | 145 | 141 |
| Cases changed for 1.0.0 (119) | 97 | 111 |
| New 1.0.0 cases (63) | 42 | 61 |

- The six unchanged cases that flipped were rerun twice on both versions: v0.9.2 103/114, v1.0.0 106/114. The drop in the unchanged cases is run-to-run noise, not a regression.
- New cases: questions before the search, stated assumptions when the user does not answer, no "alusdokumentide mustand", short protocol by default with the full 9-section protocol on request, intro focus on market research.
- Known remaining misses: workflow 2 sometimes packs several sub-questions into one numbered question; the full protocol can still add approvers or retention text that the notes did not contain.

## Not run for 1.0.0
- `scripts/launch-check.sh` (needs a signed-in throwaway config).
- Codex install smoke test.
- Real chats in Claude, ChatGPT and Microsoft Copilot.
