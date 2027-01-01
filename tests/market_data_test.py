import pytest

from vol_monitor.market_data import MarketData
from vol_monitor.option_data import OptionData


def test_valid_construction():
    obj = MarketData.construct("BTC-26MAR27-100000-P", 10, 20, 9090, 15, 100)
    assert obj.option_data == OptionData.from_ticker("BTC-26MAR27-100000-P")
    assert obj.bid == 10
    assert obj.ask == 20
    assert obj.last_price == 9090
    assert obj.mid_price == 15
    assert obj.underlying_price == 100


invalid_objects = (
    ("BTC-26MAR27-100000-X", 10, 20, 9090, 15, 100),
    ("BTC-26MAR27-100000-P", 10, 20, 9090, 25, 100),
    ("BTC-26MAR27-100000-P", 19, 20, 9090, 20, 100),
    ("BTC-26MAR27-100000-P", None, None, 9090, None, 100),
)


@pytest.mark.parametrize("ticker,bid,ask,last,mid,und", invalid_objects)
def test_invalid_construction(ticker, bid, ask, last, mid, und):
    with pytest.raises(ValueError):
        MarketData.construct(
            ticker=ticker,
            bid_price=bid,
            ask_price=ask,
            last_price=last,
            mid_price=mid,
            underlying_price=und,
        )
