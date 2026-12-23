import datetime

from .option_type import OptionType


def get_option_type(ticker: str) -> OptionType:
    if not ticker:
        raise ValueError("Ticker cannot be empty")
    identifier = ticker[-2:]
    if identifier == "-C":
        return OptionType.Call
    elif identifier == "-P":
        return OptionType.Put
    else:
        raise ValueError("Option type not parsable from ticker.")


def get_currency(ticker: str) -> str:
    if not ticker:
        raise ValueError("Ticker cannot be empty")
    split = ticker.split("-")
    if not split[0]:
        raise ValueError("Currency must not be empty")
    return split[0]


def get_expiry(ticker: str) -> datetime.date:
    if not ticker:
        raise ValueError("Ticker cannot be empty")
    split = ticker.split("-")
    if len(split) < 2:
        raise ValueError("Ticker is not parsable")
    date = datetime.datetime.strptime(split[1], "%d%b%y").date()
    return date


def get_strike(ticker: str) -> float:
    if not ticker:
        raise ValueError("Ticker cannot be empty")
    split = ticker.split("-")
    if len(split) < 3:
        raise ValueError("Ticker is not parsable")
    strike = split[2]
    if strike == "nan" or strike == "inf":
        raise ValueError("Strike must be finite")
    strike = float(split[2])
    if strike <= 0:
        raise ValueError("Strike must be positive")
    return strike
