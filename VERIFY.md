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

## Behaviour eval (Claude Code `claude -p --plugin-dir`, Sonnet, no web search, no file tools)
36 cases and 335 checks: code checks plus one judge per case. Both versions ran on the same eval set, once each. Flipped cases and the new behaviours were rerun.

| Checks | v0.9.2 | v1.0.0 |
|---|---|---|
| All | 285/335 (85.1 %) | 314/335 (93.7 %) |
| Unchanged cases (152) | 145 | 141 |
| Cases changed for 1.0.0 (119) | 97 | 111 |
| New 1.0.0 cases (63) | 42 | 61 |

- **Flipped cases.** Six cases flipped (five unchanged, one changed). Each was rerun twice on both versions: v0.9.2 103/114, v1.0.0 106/114. The 145 → 141 single-run drop reads as run-to-run noise.
- **New behaviours, 3 runs of v1.0.0.** Results are supported, not verified:
  - Questions before the search: 3/3.
  - Assumptions stated when the user does not answer: 3/3.
  - Workflow 6 is never called "alusdokumentide mustand": 3/3.
  - Short protocol by default, with Kontroll and the full version offered: 3/3.
  - Intro names market research and supplier mapping first: code checks 3/3. The judge's wording check passed 1/3.
- **Known misses:**
  - When the user already listed requirements, workflow 2 still asks for "the most important requirement" (w2-it-juht-xtee, judge 0/3).
  - Once out of three runs, the questions-only turn dropped "(2)" from the header.
  - The full protocol on request can add retention or approver text that the notes did not contain (2/3 runs). This comes from the existing template.

## Not run for 1.0.0
- `scripts/launch-check.sh` (needs a signed-in throwaway config).
- Codex install smoke test.
- Real chats in Claude, ChatGPT and Microsoft Copilot.
