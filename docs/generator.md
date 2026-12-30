# Starter story generator

This guide is for `storygame-engine` (CLI: `btg`).
Website: NEKpress.ca

`btg generate` writes a complete, playable story for you to change. It works offline and costs nothing:
the prose comes from story kits that ship with the engine.

```bash
btg generate --genre mystery --seed 42
btg play --story mystery-42
```

Genres: `mystery`, `heist`, `ghost`, `comedy`.

The same genre and seed always give the same story, on every computer. A different seed changes the
setting, the cast, the secret, the places to search, the trouble in Act 3, and whether the player can
roam or has to keep moving. Editing a kit, or updating to an engine version with edited kits, changes
what a seed gives. Stories you have already generated are plain files and never change.

## What you get

`stories/mystery-42/` with two files:

- `scenes.yaml`: 24 scenes, six of them endings, with comments that explain each part.
- `README.md`: the secret, how each ending is reached, and ideas for making the story yours.
  **It contains spoilers**, so play first.

Every generated story passes `btg lint --strict`. The tests also play every possible path through a
sample of stories, to prove that there are no dead ends and that all six endings can be reached.

## How the choices work

| The player can... | It costs | It opens |
| --- | --- | --- |
| Look around first | 1 energy | An easy way through the trouble in Act 3 |
| Trust their ally | The extra energy from going alone | The ally’s help, and the ending together |
| Search carefully | 2 energy | A clue |
| Cut a corner | 2 guilt | The same clue |

A player who looks around, trusts their ally and searches carefully will run out of energy, so something
has to give. Guilt closes one ending and opens another.

## Make it yours

1. Play it a few times. Note where you were bored.
2. Rename the cast with find and replace.
3. Rewrite the endings, then the opening, then the middle.
4. Run `btg lint --strict --story NAME` after every change.
5. When you share it, change the README too. See `docs/sharing.md`.

`btg generate` will not overwrite a story you have edited unless you add `--force`.

## Add a genre

Each genre is one YAML file in `src/btg/data/generator/`. Copy `mystery.yaml` to `western.yaml`, rewrite
the text, and `--genre western` will work. No Python is needed.

A kit contains:

- `cast`: names and pronouns. Three are drawn: the `ally`, the `rival`, and the `third` person, who the
  story is about.
- `settings`: where it happens. Each has four or more `places` to search.
- `twists`: the secret. Each has three clues (`who`, `why`, `how`), a finale, and five endings.
- `complications`: the trouble in Act 3, and the ways through it.
- `detours`: a quiet moment. `effect: rest` gives 1 energy, and `effect: amends` removes 2 guilt.
- `remix`: ideas for the author, printed in the README.

Any setting can meet any twist and any complication, so keep each one general enough to fit the others.
Leave a blank line in a text to start a new paragraph.

These slots are filled in for you. Start one with a capital letter to capitalise it, as in `${Ally}`.

- `${ally}`, `${ally_sub}`, `${ally_obj}`, `${ally_pos}`: the name, then he/she, him/her, his/her. The same
  works for `rival` and `third`.
- `${ally_role}`, `${rival_role}`, `${final_place}`, `${setting}`, `${at_setting}`: from the setting.
- `${prize}`: from the setting, if every setting in your kit has a `prize`.

After changing a kit, run `pytest -q tests/test_generate.py`. It checks every genre it finds. It will ask you
to update the pinned values at the top of the file, and to add one for a new genre.
