from pathlib import Path

import pytest

from vol_monitor.market_data import MarketData
from vol_monitor.process_data import BrokenQuoteException, get_raw_data, parse_data

test_dir = Path(__file__).parent / "test_data"


def test_get_raw_data():
    data = get_raw_data(Path(test_dir / "test_data_BTC.json"))
    assert len(data) == 3


def test_failed_raw_data():
    with pytest.raises(BrokenQuoteException):
        get_raw_data(Path(test_dir / "test_data_BTC_failed.json"))


def test_parse_data():
    data = get_raw_data(Path(test_dir / "test_data_BTC.json"))
    output, failed = parse_data(data)
    assert output[0] == MarketData.construct(
        "BTC-26MAR27-82000-C", 0.005, 0.006, 0.007, 0.0055, 50000
    )
    assert output[1] == MarketData.construct(
        "BTC-24DEC26-42000-P", None, 0.0002, 0.0002, None, 50000
    )
    assert isinstance(failed[0][1], BrokenQuoteException)
