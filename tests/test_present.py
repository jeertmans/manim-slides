import logging
from collections.abc import Iterator
from pathlib import Path

import pytest
from click.testing import CliRunner
from qtpy.QtMultimedia import QMediaPlayer
from qtpy.QtWidgets import QApplication

from manim_slides.present import present


@pytest.fixture(autouse=True)
def auto_shutdown_qapp() -> Iterator[None]:
    if app := QApplication.instance():
        app.quit()

    yield

    if app := QApplication.instance():
        app.quit()


@pytest.fixture(scope="session")
def args(slides_folder: Path) -> Iterator[tuple[str, ...]]:
    yield ("--folder", str(slides_folder), "--skip-all", "--playback-rate", "25")


def test_present(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(present, ["BasicSlide", *args])

        assert results.exit_code == 0
        assert results.stdout == ""


def test_present_without_multimedia_backend(
    args: tuple[str, ...], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Report unavailable video playback before entering the event loop."""
    monkeypatch.setattr(QMediaPlayer, "isAvailable", lambda self: False)
    monkeypatch.setattr(QApplication, "exec", lambda *args: 0)

    result = CliRunner().invoke(present, ["BasicSlide", *args])

    assert result.exit_code == 1
    assert "Qt Multimedia" in result.output
    assert "manim-slides checkhealth" in result.output
    assert "manim-slides convert" in result.output


def test_present_unexisting_slide(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(present, ["UnexistingSlide", *args])

        assert results.exit_code != 0
        assert "UnexistingSlide.json does not exist" in results.output


def test_present_full_screen(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(present, ["BasicSlide", "--fullscreen", *args])

        assert results.exit_code == 0
        assert results.stdout == ""


def test_present_hide_mouse(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(present, ["BasicSlide", "--hide-mouse", *args])

        assert results.exit_code == 0
        assert results.stdout == ""


def test_present_ignore_aspect_ratio(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(
            present, ["BasicSlide", "--aspect-ratio", "ignore", *args]
        )

        assert results.exit_code == 0
        assert results.stdout == ""


def test_present_start_at(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(present, ["BasicSlide", "--start-at", "-1,-1", *args])

        assert results.exit_code == 0
        assert results.stdout == ""


def _manim_slides_warnings(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [
        r.getMessage()
        for r in caplog.records
        if r.name == "manim-slides" and r.levelno >= logging.WARNING
    ]


def test_present_start_at_zero(
    args: tuple[str, ...], caplog: pytest.LogCaptureFixture
) -> None:
    runner = CliRunner()

    with (
        runner.isolated_filesystem(),
        caplog.at_level("WARNING", logger="manim-slides"),
    ):
        results = runner.invoke(
            present,
            [
                "BasicSlide",
                "--sacn",
                "999",
                "--sasn",
                "999",
                "--start-at",
                "0,0",
                *args,
            ],
            env={"MANIM_SLIDES_VERBOSITY": "WARNING"},
        )

        assert results.exit_code == 0
        assert results.stdout == ""
        assert _manim_slides_warnings(caplog) == []


def test_present_start_at_invalid(
    args: tuple[str, ...], caplog: pytest.LogCaptureFixture
) -> None:
    runner = CliRunner()

    # Override MANIM_SLIDES_VERBOSITY (set to "error" in CI) so Click's
    # verbosity_option does not raise the logger level above WARNING before
    # caplog captures the message.
    with (
        runner.isolated_filesystem(),
        caplog.at_level("WARNING", logger="manim-slides"),
    ):
        results = runner.invoke(
            present,
            ["BasicSlide", "--start-at", "0,1234", *args],
            env={"MANIM_SLIDES_VERBOSITY": "WARNING"},
        )

        assert results.exit_code == 0
        assert any(
            "Could not set slide index to 1234" in msg
            for msg in _manim_slides_warnings(caplog)
        )


def test_present_start_at_scene_number(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(
            present, ["BasicSlide", "BasicSlide", "--start-at-scene-number", "1", *args]
        )

        assert results.exit_code == 0
        assert results.stdout == ""


def test_present_start_at_slide_number(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(
            present, ["BasicSlide", "--start-at-slide-number", "1", *args]
        )

        assert results.exit_code == 0
        assert results.stdout == ""


def test_present_set_screen(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(present, ["BasicSlide", "--screen", "0", *args])

        assert results.exit_code == 0
        assert results.stdout == ""


@pytest.mark.skip(reason="Fails when running the whole test suite.")
def test_present_set_invalid_screen(args: tuple[str, ...]) -> None:
    runner = CliRunner()

    with runner.isolated_filesystem():
        results = runner.invoke(present, ["BasicSlide", "--screen", "999", *args])

        assert results.exit_code == 0
        assert "Invalid screen number 999" in results.stdout
