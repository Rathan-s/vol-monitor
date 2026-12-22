import json

import httpx
import pytest

from vol_monitor.mkt_data import get_currency_option_data


def test_valid():
    text = get_currency_option_data("BTC")[0]
    json_parsed = json.loads(text)
    assert json_parsed["result"][0]["instrument_name"].startswith("BTC") == True


def test_invalid():
    with pytest.raises(httpx.HTTPStatusError):
        get_currency_option_data("ABCDEFHSJKKA")
