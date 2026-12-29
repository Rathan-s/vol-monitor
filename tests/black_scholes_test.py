import pytest

from vol_monitor.black_scholes import Delta, Gamma, Theta, Vega, black_price
from vol_monitor.option_type import OptionType

options = {
    # (F, K, T, sigma, option_type, r, price, delta, gamma, vega, theta)
    (
        100,
        100,
        0.25,
        0.22,
        OptionType.Call,
        0.045,
        4.33709,
        0.51609,
        0.03581,
        19.69416,
        -8.47026,
    ),
    (
        100,
        100,
        0.25,
        0.22,
        OptionType.Put,
        0.045,
        4.33709,
        -0.47272,
        0.03581,
        19.69416,
        -8.47026,
    ),
    (
        120,
        110,
        0.5,
        0.25,
        OptionType.Call,
        0.04,
        13.77987,
        0.70500,
        0.01557,
        28.03439,
        -6.45740,
    ),
    (
        120,
        110,
        0.5,
        0.25,
        OptionType.Put,
        0.04,
        3.97788,
        -0.27520,
        0.01557,
        28.03439,
        -6.84948,
    ),
    (
        80,
        100,
        1,
        0.55,
        OptionType.Call,
        0.04,
        10.60465,
        0.43043,
        0.00864,
        30.40311,
        -7.93667,
    ),
    (
        80,
        100,
        1,
        0.55,
        OptionType.Put,
        0.04,
        29.82044,
        -0.53036,
        0.00864,
        30.40311,
        -7.16804,
    ),
    (
        50,
        52,
        0.1,
        0.30,
        OptionType.Call,
        0,
        1.09191,
        0.35719,
        0.07866,
        5.89921,
        -8.84881,
    ),
    (
        50,
        52,
        0.1,
        0.30,
        OptionType.Put,
        0,
        3.09191,
        -0.64281,
        0.07866,
        5.89921,
        -8.84881,
    ),
}


@pytest.mark.parametrize(
    "forward,strike,time_to_expiry,vol,option_type,risk_free_rate,price,delta,gamma,vega,theta",
    options,
)
def test_black_model(
    forward,
    strike,
    time_to_expiry,
    vol,
    option_type,
    risk_free_rate,
    price,
    delta,
    gamma,
    vega,
    theta,
):
    assert (
        round(
            black_price(
                forward, strike, time_to_expiry, vol, option_type, risk_free_rate
            ),
            5,
        )
        == price
    )
    assert (
        round(
            Delta(forward, strike, time_to_expiry, vol, option_type, risk_free_rate), 5
        )
        == delta
    )
    assert (
        round(
            Gamma(forward, strike, time_to_expiry, vol, option_type, risk_free_rate), 5
        )
        == gamma
    )
    assert (
        round(
            Vega(forward, strike, time_to_expiry, vol, option_type, risk_free_rate), 5
        )
        == vega
    )
    assert (
        round(
            Theta(forward, strike, time_to_expiry, vol, option_type, risk_free_rate), 5
        )
        == theta
    )
