from pathlib import Path

import pytest
import typer
from typer.testing import CliRunner

from vol_monitor.cli import find_latest

test_dir = Path(__file__).parent / "test_data"
runner = CliRunner()

import datetime
import json
from pathlib import Path

import httpx
from typer.testing import CliRunner

from vol_monitor.cli import app

runner = CliRunner()

GOOD_REPLY = json.dumps(
    {
        "result": [
            {
                "instrument_name": "BTC-25JUN27-100000-C",
                "bid_price": 0.10,
                "ask_price": 0.12,
                "mid_price": 0.11,
                "last": 0.11,
                "underlying_price": 100,
            },
            {
                "instrument_name": "BTC-25JUN27-120000-C",
                "bid_price": 0.05,
                "ask_price": 0.07,
                "mid_price": 0.06,
                "last": None,
                "underlying_price": 100,
            },
        ]
    }
)
FETCH_TIME = datetime.datetime(2026, 12, 27, 18, 0, 0, tzinfo=datetime.UTC)


def test_latest() -> None:
    latest_path = find_latest("BTC", test_dir)
    assert Path(test_dir / "BTC-2026-12-27_18:42:21.txt") == latest_path


def test_invalid() -> None:
    with pytest.raises(typer.Exit) as exc_info:
        find_latest("ETH", root=test_dir)
    assert exc_info.value.exit_code == 1


def test_snap_saves_reply(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    def fake_fetch(currency: str) -> tuple[str, datetime.datetime]:
        return GOOD_REPLY, FETCH_TIME

    monkeypatch.setattr("vol_monitor.cli.get_currency_option_data", fake_fetch)

    result = runner.invoke(app, ["snap", "BTC", "--root", str(tmp_path)])

    assert result.exit_code == 0
    files = list(tmp_path.iterdir())
    assert len(files) == 1
    assert files[0].read_text() == GOOD_REPLY


def test_snap_offline(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    def fake_fetch(currency: str) -> tuple[str, datetime.datetime]:
        raise httpx.ConnectError("offline")

    monkeypatch.setattr("vol_monitor.cli.get_currency_option_data", fake_fetch)

    result = runner.invoke(app, ["snap", "BTC", "--root", str(tmp_path)])

    assert result.exit_code == 1
    assert list(tmp_path.iterdir()) == []


def test_show_prints_strikes(tmp_path: Path) -> None:
    (tmp_path / "BTC-2026-12-27_18:00:00.txt").write_text(GOOD_REPLY)

    result = runner.invoke(app, ["show", "BTC", "--root", str(tmp_path)])

    assert result.exit_code == 0
    assert "100000" in result.stdout
    assert "120000" in result.stdout


def test_show_limit(tmp_path: Path) -> None:
    (tmp_path / "BTC-2026-12-27_18:00:00.txt").write_text(GOOD_REPLY)

    result = runner.invoke(
        app, ["show", "BTC", "--limit", "1", "--root", str(tmp_path)]
    )

    assert result.exit_code == 0
    assert "100000" in result.stdout
    assert "120000" not in result.stdout


def test_show_broken_file(tmp_path: Path) -> None:
    (tmp_path / "BTC-2026-12-27_18:00:00.txt").write_text("not json")

    result = runner.invoke(app, ["show", "BTC", "--root", str(tmp_path)])

    assert result.exit_code == 3
