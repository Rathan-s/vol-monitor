import datetime
from pathlib import Path

import httpx


def get_currency_option_data(currency: str) -> tuple[str, datetime.datetime]:
    r = httpx.get(
        f"https://www.deribit.com/api/v2/public/get_book_summary_by_currency?currency={currency}&kind=option"
    )
    time = datetime.datetime.now(datetime.UTC)
    r.raise_for_status()
    return r.text, time


def save_raw_data(
    currency: str, root: Path, data: str, time: datetime.datetime
) -> None:
    file_path = root / f"{currency}-{time:%Y-%m-%d_%H:%M:%S}.txt"
    with open(file_path, "w") as file:
        file.write(data)


if __name__ == "__main__":
    save_raw_data(
        "BTC",
        Path("/home/rathan/projects/vol-monitor/data/raw"),
        *get_currency_option_data("BTC"),
    )
