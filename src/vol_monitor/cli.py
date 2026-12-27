import json
import logging
from pathlib import Path

import pandas as pd
import typer
from httpx import HTTPError

from .api_request import get_currency_option_data, save_raw_data
from .market_data import MarketData
from .process_data import BrokenQuoteException, get_raw_data, parse_data

app = typer.Typer(no_args_is_help=True)
logger = logging.getLogger(__name__)


@app.callback()
def configs(verbose: bool = False) -> None:
    if verbose:
        logging.basicConfig(level=logging.DEBUG)
        return
    logging.basicConfig(level=logging.INFO)


@app.command()
def snap(
    currency: str,
    root: Path = Path(__file__).parents[2] / "data/raw",
) -> None:
    if not root.exists():
        logger.error("Target directory does not exits")
        raise typer.Exit(code=2)
    try:
        data, fetch_time = get_currency_option_data(currency=currency.upper())
        json_data = json.loads(data)
        quotes = json_data.get("result", None)
        if not quotes:
            raise ValueError("Data is empty")
        quote_num = len(quotes)
    except (HTTPError, ValueError) as e:
        logger.error(e)
        raise typer.Exit(code=1)
    save_raw_data(currency=currency, root=root, data=data, time=fetch_time)
    logger.info(f"{quote_num} quotes pulled from API")


@app.command()
def show(
    currency: str,
    limit: int = 40,
    root: Path = Path(__file__).parents[2] / "data/raw",
) -> None:
    if not root.exists():
        logger.error("Target directory does not exits")
        raise typer.Exit(code=2)
    latest = find_latest(currency=currency, root=root)
    try:
        data = get_raw_data(latest)
        good_rows, bad_rows = parse_data(data)
    except BrokenQuoteException as e:
        logger.error(e)
        raise typer.Exit(code=3)
    if not good_rows:
        logger.error(BrokenQuoteException("No good rows in parsed data"))
        raise typer.Exit(code=4)
    logger.info(
        f"Number of good rows: {len(good_rows)}, Number of bad rows: {len(bad_rows)}"
    )
    df = rows_to_dataframe(good_rows)
    print(df.head(limit).to_string(na_rep="None"))
    logger.info(f"Showing: {latest}")


def find_latest(currency: str, root: Path) -> Path:
    data_list = list(root.glob(f"{currency.upper()}*.txt"))
    if not data_list:
        logger.error(ValueError("No files for the given currency exist in directory"))
        raise typer.Exit(code=1)
    return max(data_list)


def rows_to_dataframe(rows: list[MarketData]) -> pd.DataFrame:
    dataframe_list = []
    for row in rows:
        dataframe_list.append(
            {
                **row.option_data.__dict__,
                **{
                    key: value
                    for (key, value) in row.__dict__.items()
                    if key != "option_data"
                },
            }
        )
    df = pd.DataFrame(dataframe_list)
    df = df.set_index(["expiry", "strike"]).sort_index()
    return df
