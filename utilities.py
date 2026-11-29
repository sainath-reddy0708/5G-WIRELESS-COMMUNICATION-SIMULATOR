import math


def dbm_to_watts(power_dbm):
    return 10 ** ((power_dbm - 30) / 10)


def watts_to_dbm(power_watts):
    if power_watts <= 0:
        raise ValueError("Power must be positive.")

    return 10 * math.log10(power_watts) + 30


def linear_to_db(value):
    if value <= 0:
        raise ValueError("Value must be positive.")

    return 10 * math.log10(value)


def db_to_linear(value_db):
    return 10 ** (value_db / 10)


def calculate_noise_power(bandwidth_hz, noise_figure_db):
    thermal_noise_dbm = (
        -174 + 10 * math.log10(bandwidth_hz)
        + noise_figure_db
    )

    return thermal_noise_dbm
