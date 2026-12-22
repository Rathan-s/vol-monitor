import pytest

from vol_monitor.option_type import OptionType
from vol_monitor.ticker_analysis import option_type


def test_call():
    option = option_type("BTC-26MAR27-100000-C")
    assert option == OptionType.Call


def test_put():
    option = option_type("BTC-26MAR27-100000-P")
    assert option == OptionType.Put


def test_invalid_option_type():
    with pytest.raises(ValueError):
        option_type("BTC-26MAR27-100000-X")
