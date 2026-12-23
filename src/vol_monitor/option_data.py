import datetime
from dataclasses import dataclass

from .option_type import OptionType
from .ticker_analysis import *


@dataclass(frozen=True)
class OptionData:
    option_type: OptionType
    currency: str
    expiry: datetime.date
    strike: float

    @classmethod
    def from_ticker(cls, ticker: str) -> "OptionData":
        option_type = get_option_type(ticker=ticker)
        currency = get_currency(ticker=ticker)
        expiry = get_expiry(ticker=ticker)
        strike = get_strike(ticker=ticker)
        return cls(option_type, currency, expiry, strike)
