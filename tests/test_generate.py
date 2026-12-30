from __future__ import annotations

import hashlib
from collections import deque
from pathlib import Path

import pytest

from btg.cli import main
from btg.engine import apply_choice, available_choices, load_story, load_story_text
from btg.generate import generate_story, list_genres, write_generated_story
from btg.lint import lint_story
from btg.state import GameState

GENRES = list_genres()
ENDINGS = {
    "ending_quiet",
    "ending_together",
    "ending_alone",
    "ending_bargain",
    "ending_wrong",
    "ending_walk_away",
}

# If you edit a story kit on purpose, these change. Copy the new values in from the failure.
PINNED = {
    "comedy": "82ab2950bf062a32d2503b83ccf1818f568895ced990f81e579aee88842872ef",
    "ghost": "899ecb1ef43289f268bac46276b7c9ab52fffb85e59c181a48ade6096c408ff7",
    "heist": "49dfe72cfa71b7754872a1cc5dac953dc9fe2e9c4a890ef23befb2aa96dc423d",
    "mystery": "75b65078273370238794d0524a4f9320c106de820db3ca9922320424df82ff18",
}


@pytest.mark.parametrize("genre", GENRES)
def test_same_seed_same_story_on_every_platform(genre: str) -> None:
    a = generate_story(genre, 42)
    b = generate_story(genre, 42)
    assert a == b
    sha = hashlib.sha256((a.scenes_text + a.readme_text).encode("utf-8")).hexdigest()
    assert sha == PINNED[genre]


@pytest.mark.parametrize("genre", GENRES)
def test_seeds_give_variety(genre: str) -> None:
    stories = {generate_story(genre, seed).scenes_text.split("\n", 1)[1] for seed in range(50)}
    assert len(stories) == 50


@pytest.mark.parametrize("genre", GENRES)
def test_every_story_is_lint_clean_and_fully_filled_in(genre: str) -> None:
    for seed in range(60):
        made = generate_story(genre, seed)
        assert lint_story(load_story_text(made.scenes_text)) == []
        assert "$" not in made.scenes_text + made.readme_text


@pytest.mark.parametrize("genre", GENRES)
@pytest.mark.parametrize("seed", range(25))
def test_no_dead_ends_and_every_ending_can_be_reached(genre: str, seed: int) -> None:
    """Play every possible path, not just one."""
    story = load_story_text(generate_story(genre, seed).scenes_text)

    def key(scene_id: str, st: GameState) -> tuple[object, ...]:
        return (scene_id, st.energy, st.guilt, tuple(sorted(st.flags)))

    seen = {key(story.start, GameState())}
    queue = deque([(story.start, GameState())])
    leads_to: dict[tuple[object, ...], set[tuple[object, ...]]] = {}
    finished: set[tuple[object, ...]] = set()
    visited: set[str] = set()
    while queue:
        scene_id, st = queue.popleft()
        here = key(scene_id, st)
        visited.add(scene_id)
        if story.scenes[scene_id].terminal:
            finished.add(here)
            continue
        options = available_choices(story.scenes[scene_id], st)
        assert options, f"dead end at {here}"
        labels = [ch.label for ch in options]
        assert len(labels) == len(set(labels)), f"two identical choices at {here}"
        assert scene_id != "showdown" or len(options) >= 2
        for i in range(len(options)):
            nxt, new_st, _ = apply_choice(story.scenes, scene_id, st, i)
            leads_to.setdefault(key(nxt, new_st), set()).add(here)
            if key(nxt, new_st) not in seen:
                seen.add(key(nxt, new_st))
                queue.append((nxt, new_st))

    assert visited == set(story.scenes)
    assert {s for s in visited if story.scenes[s].terminal} == ENDINGS

    # Walk backwards from the endings: every position a player can be in still leads to one.
    can_finish = set(finished)
    todo = list(finished)
    while todo:
        for prev in leads_to.get(todo.pop(), set()) - can_finish:
            can_finish.add(prev)
            todo.append(prev)
    assert can_finish == seen


def test_write_refuses_to_overwrite_and_writes_nothing(tmp_path: Path) -> None:
    out = tmp_path / "s"
    out.mkdir()
    (out / "README.md").write_text("mine", encoding="utf-8")
    made = generate_story("ghost", 1)
    with pytest.raises(ValueError, match="Refusing to overwrite"):
        write_generated_story(out, made)
    assert [p.name for p in out.iterdir()] == ["README.md"]

    scenes_path = write_generated_story(out, made, force=True)
    assert b"\r\n" not in scenes_path.read_bytes()
    assert load_story(scenes_path).title == made.title


def test_cli_generate_then_lint_pack_and_verify(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    assert main(["generate", "--genre", "mystery", "--seed", "42"]) == 0
    assert "btg play --story mystery-42" in capsys.readouterr().out
    assert main(["lint", "--strict", "--story", "mystery-42"]) == 0
    assert main(["pack-story", "stories/mystery-42", "--out", "m.pack.zip"]) == 0
    assert main(["verify-pack", "m.pack.zip"]) == 0

    # A second run will not touch a story you may have edited.
    assert main(["generate", "--genre", "mystery", "--seed", "42"]) == 2


def test_cli_generate_title_out_and_random_seed(tmp_path: Path) -> None:
    out = tmp_path / "mine"
    title = 'The "Quiet" \\ Hour'
    assert main(["generate", "--genre", "comedy", "--title", title, "--out", str(out)]) == 0
    assert load_story(out / "scenes.yaml").title == title


def test_unknown_genre_and_bad_seed_are_refused() -> None:
    with pytest.raises(ValueError, match="Unknown genre"):
        generate_story("opera", 1)
    with pytest.raises(ValueError, match="seed"):
        generate_story("ghost", -1)
