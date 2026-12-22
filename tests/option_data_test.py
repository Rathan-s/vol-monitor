import datetime

import pytest

from vol_monitor.option_data import OptionData
from vol_monitor.option_type import OptionType


def test_OptionData_class():
    ticker = "BTC-26MAR27-100000-P"
    optiondata = OptionData(ticker=ticker)
    assert optiondata.currency == "BTC"
    assert optiondata.strike == pytest.approx(100000)
    assert optiondata.option_type == OptionType.Put
    assert optiondata.expiry == datetime.date(2027, 3, 26)
