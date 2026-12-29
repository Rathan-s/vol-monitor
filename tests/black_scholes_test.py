import pytest

from vol_monitor.black_scholes import Delta, Gamma, Theta, Vega, black_price
from vol_monitor.option_type import OptionType

options = {
    # (F, K, T, sigma, option_type, r, price, delta, gamma, vega, theta)
    (100, 100, 0.25, 0.22, OptionType.Call, 0.045, 4.34, 0.52, 0.04, 19.69, -8.47),
    (100, 100, 0.25, 0.22, OptionType.Put, 0.045, 4.34, -0.47, 0.04, 19.69, -8.47),
    (120, 110, 0.5, 0.25, OptionType.Call, 0.04, 13.78, 0.71, 0.02, 28.03, -6.46),
    (120, 110, 0.5, 0.25, OptionType.Put, 0.04, 3.98, -0.28, 0.02, 28.03, -6.85),
    (80, 100, 1, 0.55, OptionType.Call, 0.04, 10.60, 0.43, 0.01, 30.40, -7.94),
    (80, 100, 1, 0.55, OptionType.Put, 0.04, 29.82, -0.53, 0.01, 30.40, -7.17),
    (50, 52, 0.1, 0.30, OptionType.Call, 0, 1.09, 0.36, 0.08, 5.90, -8.85),
    (50, 52, 0.1, 0.30, OptionType.Put, 0, 3.09, -0.64, 0.08, 5.90, -8.85),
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
            2,
        )
        == price
    )
    assert (
        round(
            Delta(forward, strike, time_to_expiry, vol, option_type, risk_free_rate), 2
        )
        == delta
    )
    assert (
        round(
            Gamma(forward, strike, time_to_expiry, vol, option_type, risk_free_rate), 2
        )
        == gamma
    )
    assert (
        round(
            Vega(forward, strike, time_to_expiry, vol, option_type, risk_free_rate), 2
        )
        == vega
    )
    assert (
        round(
            Theta(forward, strike, time_to_expiry, vol, option_type, risk_free_rate), 2
        )
        == theta
    )
