from .option_data import OptionData


class MarketData:
    def __init__(
        self,
        ticker: str,
        bid: float,
        ask: float,
        last_price: float | None,
        mid_price: float,
    ) -> None:
        self.option_data = OptionData.from_ticker(ticker=ticker)
        self.currency = self.option_data.currency
        self.expiry = self.option_data.expiry
        self.strike = self.option_data.strike
        self.option_type = self.option_data.option_type
        if bid >= ask:
            raise ValueError("Bid must be less than ask.")
        if not (bid < mid_price < ask):
            raise ValueError("Mid price must be strictly between bid and ask.SSSS")
        self.bid = bid
        self.ask = ask
        self.last_price = last_price
        self.mid_price = mid_price

    def __eq__(self, other):
        if not other.isinstance(MarketData):
            return False
        return all(
            getattr(self, x, None) == getattr(other, x, None)
            for x in ("option_data", "bid", "ask", "last_price", "mid_price")
        )
