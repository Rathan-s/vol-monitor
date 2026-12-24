import json
from pathlib import Path
from typing import Any

from .market_data import MarketData


class BrokenQuoteException(Exception):
    pass


def get_raw_data(file_path: Path) -> Any:
    try:
        with open(file_path, "r") as file:
            data = json.load(file)
        if not data.get("results", None):
            raise BrokenQuoteException("No valid quotes in file")
    except (json.decoder.JSONDecodeError, TypeError) as e:
        raise BrokenQuoteException(e)
    return data["result"]


def parse_data(
    options: list[dict[str, Any]],
) -> tuple[list[MarketData], list[tuple[dict[str, Any], BrokenQuoteException]]]:
    output_list = []
    bad_rows = []
    for option in options:
        ticker = option.get("instrument_name", None)
        if ticker is None:
            bad_rows.append((option, BrokenQuoteException("Missing Ticker")))
            continue

        def to_float(x: str | None) -> float | None:
            return float(x) if x is not None else None

        try:
            mid = to_float(option.get("mid_price", None))
            bid = to_float(option.get("bid_price", None))
            ask = to_float(option.get("ask_price", None))
            last = to_float(option.get("last", None))
            if mid is None and bid is not None and ask is not None:
                mid = (bid + ask) / 2
            temp = MarketData.construct(
                ticker=ticker,
                bid_price=bid,
                ask_price=ask,
                last_price=last,
                mid_price=mid,
            )
            output_list.append(temp)
        except ValueError as e:
            bad_rows.append((option, BrokenQuoteException(e)))
    return output_list, bad_rows


if __name__ == "__main__":
    data = get_raw_data(
        Path("/home/rathan/projects/vol-monitor/data/raw/BTC-2026-12-23_18:50:27.txt")
    )
    print(type(data[0]["last"]))
