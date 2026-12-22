from .option_type import OptionType


def option_type(ticker: str) -> OptionType:
    identifier = ticker[-1]
    if identifier == "C":
        return OptionType.Call
    elif identifier == "P":
        return OptionType.Put
    else:
        raise ValueError("Option type not parsable from ticker.")
