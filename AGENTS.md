# Repo juhised

- Kanooniline sisu on `plugins/innovatsioonihanke-agent/skills/`. Muuda ainult seal.
- Hoia versioon identne neis failides: `.claude-plugin/marketplace.json`, `plugins/innovatsioonihanke-agent/.claude-plugin/plugin.json`, `plugins/innovatsioonihanke-agent/.codex-plugin/plugin.json`, `copilot/source/manifest.json`, `CHANGELOG.md`.
- Iga oskuse kaustanimi = `name` frontmatteris; igal oskusel on `agents/openai.yaml`.
- Repos ei ole isikuandmeid, e-posti aadresse, testijate nimesid, saladusi ega sisemisi tee-viiteid.
- Enne commit'i: `python3 scripts/validate.py`.
- Otse `main`'i ei push'i: luba hook'id käsuga `git config core.hooksPath .githooks`.
