from dataclasses import dataclass

from .ticker_analysis import *


@dataclass
class OptionData:
    def __init__(self, ticker: str) -> None:
        self.ticker = ticker
        self.option_type = get_option_type(ticker=ticker)
        self.currency = get_currency(ticker=ticker)
        self.expiry = get_expiry(ticker=ticker)
        self.strike = get_strike(ticker=ticker)
