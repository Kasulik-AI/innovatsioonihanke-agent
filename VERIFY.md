# VERIFY (v0.9.1)

## Codex format (verified 2026-12-08)
- Sources: Context7 `/openai/codex` (core-plugins `manifest.rs`, `marketplace.rs`); https://developers.openai.com/plugins/build/plugins ; kristopet/kristo-personal (private reference repo; uses only `.claude-plugin/` marketplace and per-skill `agents/openai.yaml` with `interface: display_name / short_description / default_prompt`, no `.codex-plugin`, no `.agents/`).
- `.codex-plugin/plugin.json`: camelCase fields (name, version, description, keywords, skills `./...`, interface.displayName/shortDescription/longDescription/developerName/category/defaultPrompt). Matches ours. OpenAI now prefers a root `plugin.json` (Agent Plugins v1) but states `.codex-plugin/plugin.json` stays supported as fallback.
- Fix applied: added Codex marketplace `.agents/plugins/marketplace.json` (source.local path `./plugins/innovatsioonihanke-agent`, policy.installation/authentication, category).
- `agents/openai.yaml` fields (`interface.display_name`, `short_description`, `default_prompt` with `$skill-name`) match the reference repo: unchanged.

## Codex smoke test (codex-cli 0.171.0-alpha, throwaway CODEX_HOME, no sign-in)
`codex plugin marketplace add <repo>` OK; `codex plugin add innovatsioonihanke-agent@innovatsioonihanke-agent` OK; `codex plugin list` shows installed, enabled, 0.9.1; 7 SKILL.md present in plugin cache. Skill execution not tested (needs auth).

## Claude launch check: NOT RUN
Throwaway CLAUDE_CONFIG_DIR is not signed in ("Not logged in") and no API key/token was available; real credentials were deliberately not copied. Run `scripts/launch-check.sh` after `CLAUDE_CONFIG_DIR=/tmp/innohange-launch/cfg claude /login`. It records Skill-tool trigger and the closing "Järgmine samm: kas ...?" per skill (7 runs).

| skill | triggered | contract |
|---|---|---|
| all 7 | untested | untested |

## Validators
`python3 scripts/validate.py` OK; `claude plugin validate .` passed (installing the marketplace/plugin in the throwaway config also succeeded).

## Launch check 08.12 (claude -p, --plugin-dir, haiku)
All 7 skills triggered and ended with one "Järgmine samm: kas …?" offer after adding the answer-ending rule to the six workflow skills. Market mapping needed WebSearch allowed; it then triggered on haiku and sonnet.
