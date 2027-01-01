from dataclasses import dataclass

from .option_data import OptionData


@dataclass(frozen=True)
class MarketData:
    option_data: OptionData
    bid: float | None
    ask: float | None
    last_price: float | None
    mid_price: float | None
    underlying_price: float | None

    @classmethod
    def construct(
        cls,
        ticker: str,
        bid_price: float | None,
        ask_price: float | None,
        last_price: float | None,
        mid_price: float | None,
        underlying_price: float | None,
    ) -> "MarketData":
        option = OptionData.from_ticker(ticker=ticker)
        return cls(
            option, bid_price, ask_price, last_price, mid_price, underlying_price
        )

    def __post_init__(self) -> None:
        if self.bid is None and self.ask is None and self.mid_price is None:
            raise ValueError("Atleast one of mid, ask and bid must be a valid value")
        if self.underlying_price is None:
            raise ValueError("Must have valid underlying price")
        if (
            isinstance(self.bid, float | int)
            and isinstance(self.ask, float | int)
            and self.bid >= self.ask
        ):
            raise ValueError("Bid must be less than ask.")
        if (
            isinstance(self.bid, float | int)
            and isinstance(self.ask, float | int)
            and isinstance(self.mid_price, float | int)
            and not (self.bid < self.mid_price < self.ask)
        ):
            raise ValueError("Mid price must be strictly between bid and ask")
