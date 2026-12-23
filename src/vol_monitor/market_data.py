from .option_data import OptionData


class MarketData:
    def __init__(
        self,
        ticker: str,
        bid: float | None,
        ask: float | None,
        last_price: float | None,
        mid_price: float | None,
    ) -> None:
        self.option_data = OptionData.from_ticker(ticker=ticker)
        self.currency = self.option_data.currency
        self.expiry = self.option_data.expiry
        self.strike = self.option_data.strike
        self.option_type = self.option_data.option_type
        if any(x is None for x in (mid_price, bid, ask)):
            raise ValueError("Mid, Bid and Ask prices must be provided.")
        if bid >= ask:  # type:ignore
            raise ValueError("Bid must be less than ask.")
        if not (bid < mid_price < ask):  # type: ignore
            raise ValueError("Mid price must be strictly between bid and ask.SSSS")
        self.bid = bid
        self.ask = ask
        self.last_price = last_price
        self.mid_price = mid_price
