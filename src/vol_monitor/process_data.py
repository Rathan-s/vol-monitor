import json
from pathlib import Path
from typing import Any

from .market_data import MarketData


def get_raw_data(file_path: Path) -> Any:
    with open(file_path, "r") as file:
        data = json.load(file)
    return data["result"]


def parse_data(options: list[dict[str, Any]]) -> list[MarketData]:
    output_list = []
    for option in options:
        ticker = option.get("instrument_name", None)
        if ticker is None:
            continue

        def to_float(x: str | None) -> float | None:
            return float(x) if x is not None else None

        mid = to_float(option.get("mid_price", None))
        bid = to_float(option.get("bid_price", None))
        ask = to_float(option.get("ask_price", None))
        if mid is None and bid is not None and ask is not None:
            mid = (bid + ask) / 2
        last = to_float(option.get("last", None))
        try:
            temp = MarketData(ticker, bid, ask, last, mid)
            output_list.append(temp)
        except ValueError:
            continue
    return output_list


if __name__ == "__main__":
    data = get_raw_data(
        Path("/home/rathan/projects/vol-monitor/data/raw/BTC-2026-12-23_18:50:27.txt")
    )
    print(type(data[0]["last"]))
