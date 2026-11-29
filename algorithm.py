import math

from utilities import (
    dbm_to_watts,
    linear_to_db,
    db_to_linear,
    calculate_noise_power
)


SPEED_OF_LIGHT = 3e8


def calculate_path_loss(frequency_ghz, distance_m):

    frequency_hz = frequency_ghz * 1e9

    path_loss = 20 * math.log10(
        (4 * math.pi * distance_m * frequency_hz)
        / SPEED_OF_LIGHT
    )

    return path_loss


def calculate_received_power(
    transmit_power_dbm,
    path_loss_db
):

    return transmit_power_dbm - path_loss_db


def calculate_snr(
    received_power_dbm,
    noise_power_dbm
):

    return received_power_dbm - noise_power_dbm


def calculate_channel_capacity(
    bandwidth_hz,
    snr_db
):

    snr_linear = db_to_linear(snr_db)

    capacity = bandwidth_hz * math.log2(
        1 + snr_linear
    )

    return capacity


def calculate_qpsk_ber(snr_db):

    snr_linear = db_to_linear(snr_db)

    ber = 0.5 * math.erfc(
        math.sqrt(snr_linear)
    )

    return ber


def run_simulation(config):

    config.validate()

    bandwidth_hz = config.bandwidth_mhz * 1e6

    path_loss = calculate_path_loss(
        config.frequency_ghz,
        config.distance_m
    )

    received_power = calculate_received_power(
        config.transmit_power_dbm,
        path_loss
    )

    noise_power = calculate_noise_power(
        bandwidth_hz,
        config.noise_figure_db
    )

    snr = calculate_snr(
        received_power,
        noise_power
    )

    capacity = calculate_channel_capacity(
        bandwidth_hz,
        snr
    )

    ber = calculate_qpsk_ber(snr)

    return {
        "path_loss_db": path_loss,
        "received_power_dbm": received_power,
        "noise_power_dbm": noise_power,
        "snr_db": snr,
        "capacity_mbps": capacity / 1e6,
        "ber": ber
    }
