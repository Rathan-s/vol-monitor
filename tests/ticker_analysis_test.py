import datetime

import pytest

from vol_monitor.option_type import OptionType
from vol_monitor.ticker_analysis import *


def test_call():
    option = get_option_type("BTC-26MAR27-100000-C")
    assert option == OptionType.Call


def test_put():
    option = get_option_type("BTC-26MAR27-100000-P")
    assert option == OptionType.Put


def test_invalid_option_type():
    with pytest.raises(ValueError):
        get_option_type("BTC-26MAR27-100000-X")


def test_currency():
    assert get_currency("BTC-26MAR27-100000-P") == "BTC"


def test_expiry():
    assert get_expiry("BTC-26MAR27-100000-P") == datetime.date(2027, 3, 26)


def test_strike():
    assert get_strike("BTC-26MAR27-100000-P") == pytest.approx(100000)
