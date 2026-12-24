import datetime

import pytest

from vol_monitor.option_data import OptionData
from vol_monitor.option_type import OptionType


def test_OptionData_class():
    ticker = "BTC-26MAR27-100000-P"
    optiondata = OptionData.from_ticker(ticker=ticker)
    assert optiondata.currency == "BTC"
    assert optiondata.strike == pytest.approx(100000)
    assert optiondata.option_type == OptionType.Put
    assert optiondata.expiry == datetime.date(2027, 3, 26)


def test_OptionData_equality():
    BTC = "BTC-26MAR27-100000-P"
    ETH = "ETH-26MAR27-100000-P"
    option_BTC = OptionData.from_ticker(BTC)
    option_ETH = OptionData.from_ticker(ETH)
    assert option_BTC != option_ETH


badnames = (
    "BTC-26MAR27-foo-100000-P",
    "-26MAR27-100000-C",
    "BTC-26MAR27-0-P",
    "BTC-26MAR27-100000-X",
    "BTC-26MAR27-nan-P",
    "BTC-26MAR27-inf-P",
)


@pytest.mark.parametrize("ticker", badnames)
def test_BadName(ticker: str):
    with pytest.raises(ValueError):
        OptionData.from_ticker(ticker=ticker)
