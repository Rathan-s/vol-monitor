import datetime
from dataclasses import dataclass

from .option_type import OptionType
from .ticker_analysis import get_currency, get_expiry, get_option_type, get_strike


@dataclass(frozen=True)
class OptionData:
    option_type: OptionType
    currency: str
    expiry: datetime.date
    strike: float

    @classmethod
    def from_ticker(cls, ticker: str) -> "OptionData":
        if len(ticker.split("-")) != 4:
            raise ValueError("Ticker is not of the correct format.")
        option_type = get_option_type(ticker=ticker)
        currency = get_currency(ticker=ticker)
        expiry = get_expiry(ticker=ticker)
        strike = get_strike(ticker=ticker)
        return cls(option_type, currency, expiry, strike)
