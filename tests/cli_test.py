from pathlib import Path

import pandas as pd
import pytest
import typer

from vol_monitor.cli import find_latest, rows_to_dataframe

test_dir = Path(__file__).parent / "test_data"


def test_latest() -> None:
    latest_path = find_latest("BTC", test_dir)
    assert Path(test_dir / "BTC-2026-12-27_18:42:21.txt") == latest_path


def test_invalid() -> None:
    with pytest.raises(typer.Exit) as exc_info:
        find_latest("ETH", root=test_dir)
        assert exc_info.value.exit_code == 1
