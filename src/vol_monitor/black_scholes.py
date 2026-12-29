from math import erf, exp, log, pi, sqrt

from .option_type import OptionType


def normal_cdf(x: float) -> float:
    return (1.0 + erf(x / sqrt(2.0))) / 2.0


def normal_pdf(x: float) -> float:
    return exp(-x * x / 2.0) / (sqrt(2 * pi))


def get_d_1(
    forward: float,
    strike: float,
    time_to_expiry: float,
    vol: float,
) -> float:
    return (log(forward / strike) + 0.5 * vol * vol * time_to_expiry) / (
        vol * sqrt(time_to_expiry)
    )


def black_price(
    forward: float,
    strike: float,
    time_to_expiry: float,
    vol: float,
    option_type: OptionType,
    risk_free_rate: float = 0,
) -> float:
    if forward <= 0 or strike <= 0:
        raise ValueError("Forward and strike must be strictly positive")
    if vol <= 0:
        raise ValueError("Volatility must be strictly positive")
    if time_to_expiry <= 0 and option_type == OptionType.Call:
        return max(forward - strike, 0)
    if time_to_expiry <= 0 and option_type == OptionType.Put:
        return max(strike - forward, 0)
    d_1 = get_d_1(forward, strike, time_to_expiry, vol)
    d_2 = d_1 - vol * sqrt(time_to_expiry)
    discount = exp(-risk_free_rate * time_to_expiry)

    if option_type == OptionType.Call:
        return discount * (forward * normal_cdf(d_1) - strike * normal_cdf(d_2))
    elif option_type == OptionType.Put:
        return discount * (strike * normal_cdf(-d_2) - forward * normal_cdf(-d_1))
    else:
        raise NotImplementedError("Option type is not supported")


def Delta(
    forward: float,
    strike: float,
    time_to_expiry: float,
    vol: float,
    option_type: OptionType,
    risk_free_rate: float = 0,
) -> float:
    if time_to_expiry <= 0:
        raise ValueError("Time to expiry must be positive for greeks")
    if vol <= 0:
        raise ValueError("Vol must be strictly positive")
    if option_type == OptionType.Call:
        return exp(-risk_free_rate * time_to_expiry) * normal_cdf(
            get_d_1(forward, strike, time_to_expiry, vol)
        )
    elif option_type == OptionType.Put:
        return exp(-risk_free_rate * time_to_expiry) * (
            normal_cdf(get_d_1(forward, strike, time_to_expiry, vol)) - 1
        )
    else:
        raise NotImplementedError("Option type is not supported")


def Gamma(
    forward: float,
    strike: float,
    time_to_expiry: float,
    vol: float,
    option_type: OptionType,
    risk_free_rate: float = 0,
) -> float:
    if time_to_expiry <= 0:
        raise ValueError("Time to expiry must be positive for greeks")
    if vol <= 0:
        raise ValueError("Vol must be strictly positive")
    if option_type == OptionType.Call or option_type == OptionType.Put:
        return (
            exp(-risk_free_rate * time_to_expiry)
            * normal_pdf(get_d_1(forward, strike, time_to_expiry, vol))
            / (forward * vol * sqrt(time_to_expiry))
        )
    else:
        raise NotImplementedError("Option type is not supported")


def Vega(
    forward: float,
    strike: float,
    time_to_expiry: float,
    vol: float,
    option_type: OptionType,
    risk_free_rate: float = 0,
) -> float:
    if time_to_expiry <= 0:
        raise ValueError("Time to expiry must be positive for greeks")
    if vol <= 0:
        raise ValueError("Vol must be strictly positive")
    if option_type == OptionType.Call or option_type == OptionType.Put:
        return (
            exp(-risk_free_rate * time_to_expiry)
            * forward
            * normal_pdf(get_d_1(forward, strike, time_to_expiry, vol))
            * sqrt(time_to_expiry)
        )
    else:
        raise NotImplementedError("Option type is not supported")


def Theta(
    forward: float,
    strike: float,
    time_to_expiry: float,
    vol: float,
    option_type: OptionType,
    risk_free_rate: float = 0,
) -> float:
    if time_to_expiry <= 0:
        raise ValueError("Time to expiry must be positive for greeks")
    if vol <= 0:
        raise ValueError("Vol must be strictly positive")
    if option_type == OptionType.Call or option_type == OptionType.Put:
        return risk_free_rate * black_price(
            forward, strike, time_to_expiry, vol, option_type, risk_free_rate
        ) - exp(-risk_free_rate * time_to_expiry) * forward * normal_pdf(
            get_d_1(forward, strike, time_to_expiry, vol)
        ) * vol / (2 * sqrt(time_to_expiry))
    else:
        raise NotImplementedError("Option type is not supported")
