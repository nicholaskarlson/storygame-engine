# Changelog

## Unreleased

- Generator: `btg generate --genre {mystery,heist,ghost,comedy} --seed N` writes an editable starter story, offline. The same seed always gives the same story. See `docs/generator.md`.
- Engine: merged the newer engine from `the-night-key`: multi-file stories (`includes:`), stat gates (`requires_state` / `forbids_state`), text templates (`{energy}`, `{flags}`), `set_flags` / `clear_flags` aliases, and `btg play PATH`.
- Engine: `btg play` now prints the text of the ending.
- Fix: `btg replay --story` works on multi-file stories (it only worked with `--pack`).
- Fix: folders and packs now merge `includes:` with the same code, so they always agree.
- Fix: `btg init-story stories/NAME` returned an error code after succeeding, and a title containing quotes produced broken YAML.
- Fix: lint notices a start scene whose choices are all locked by stats, not only by flags.
- Packaging: `license` in `pyproject.toml` uses the current format. setuptools warns that it will stop supporting the old one in February 2027.
- Docs: website is NEKpress.ca.
- PR9: cleanup drop-in apply notes + fix play.ps1 arg forwarding

## 0.1.0 (book companion)

- PR1: decouple proof gate from book/audio extras; rename to storygame-engine
- PR2: remove KDP/DOCX builder; remove DOCX/exports steps from CI
- PR3: remove audiobook export tooling
- PR4: authoring docs bundle (authoring/commands/sharing/troubleshooting)
- PR5: list-stories + --story shorthand; stricter Windows verify
- PR6: sanitize Windows snippets; friendlier YAML parse errors
- PR7: one-command play scripts (play.ps1 + play.sh)
- PR8: public repo polish (templates, contributing, release docs, press checklist)
