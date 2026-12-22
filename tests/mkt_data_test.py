import datetime
import json
import os
from pathlib import Path

import httpx
import pytest

from vol_monitor.mkt_data import get_currency_option_data, save_raw_data


def test_valid():
    text = get_currency_option_data("BTC")[0]
    json_parsed = json.loads(text)
    assert json_parsed["result"][0]["instrument_name"].startswith("BTC") == True


def test_invalid():
    with pytest.raises(httpx.HTTPStatusError):
        get_currency_option_data("ABCDEFHSJKKA")


def test_save():
    time = datetime.datetime.now(datetime.UTC)
    currency = "BTC"
    data = "Test text"
    root = Path("./data/raw/")
    save_raw_data(currency=currency, root=root, data=data, time=time)
    path = root / f"{currency}-{time:%Y-%m-%d_%H:%M:%S}.txt"
    assert os.path.exists(path)
    with open(path, "r") as file:
        assert data == file.read()
    os.remove(path)
