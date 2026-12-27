import contextlib
import io
import sys

import pytest

import tyro


def _helptext(**kwargs: object) -> str:
    def main(x: int) -> int:
        return x

    target = io.StringIO()
    with pytest.raises(SystemExit), contextlib.redirect_stdout(target):
        tyro.cli(main, args=["--help"], **kwargs)  # type: ignore[arg-type]
    return target.getvalue()


def test_default_prog_is_script_filename(monkeypatch: pytest.MonkeyPatch) -> None:
    """The default prog should be the script filename, as in argparse."""
    monkeypatch.setattr(sys, "argv", ["/tmp/some/path/demo.py"])
    helptext = _helptext()
    assert helptext.splitlines()[0].startswith("usage: demo.py")
    assert "/tmp/some/path/demo.py" not in helptext


def test_explicit_prog_is_preserved(monkeypatch: pytest.MonkeyPatch) -> None:
    """An explicit prog should be used unchanged."""
    monkeypatch.setattr(sys, "argv", ["/tmp/some/path/demo.py"])
    helptext = _helptext(prog="custom-name")
    assert helptext.splitlines()[0].startswith("usage: custom-name")
