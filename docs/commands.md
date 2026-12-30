# Command reference

This guide is for `storygame-engine` (CLI: `btg`).
Website: NEKpress.ca

## Story discovery

- `btg list-stories` — list story projects under `stories/`

## Start a story

- `btg init-story DIR --title "My Story"` — a small three-scene template
- `btg generate --genre GENRE --seed NUMBER` — a complete starter story in `stories/GENRE-NUMBER/`
  - genres: `mystery`, `heist`, `ghost`, `comedy`
  - leave out `--seed` and one is chosen (and printed) for you
  - `--title "My Title"`, `--out DIR`, `--force` (overwrite)
  - see `docs/generator.md`

## Play

- `btg play` — play the default story
- `btg play --story NAME` — play `stories/NAME/scenes.yaml`
- `btg play PATH` — play a story YAML file (positional, same as `--scenes PATH`)
- `btg play --scenes PATH` — play a story YAML file
- `btg play --pack PATH` — play a story pack zip
- `btg play --start SCENE_ID` — override start scene
- `btg play --save SAVE.json` — autosave after each choice

## Resume

- `btg resume --save SAVE.json` — resume
- `btg resume --force` — ignore story-hash mismatch (not recommended)

## Lint

- `btg lint --strict --story NAME` — validate `stories/NAME/scenes.yaml`
- `btg lint --strict PATH` — validate authoring errors (positional, same as `--scenes PATH`)
- `btg lint --strict --scenes PATH` — validate authoring errors
- `btg lint --pack PATH` — validate a pack

## Replay

- `btg replay --script PATH --story NAME`
- `btg replay --script PATH PATH` — deterministic replay (positional scenes path, same as `--scenes PATH`)
- `btg replay --script PATH --scenes PATH` — deterministic replay from a script file

## Packing

- `btg pack-story STORY_DIR --out OUT.pack.zip`
- `btg verify-pack OUT.pack.zip`
- `btg ls-pack OUT.pack.zip`
- `btg unpack-story OUT.pack.zip --out DIR`

## Convenience scripts

- Windows: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/play.ps1`
- macOS/Ubuntu: `bash scripts/play.sh`
