import sys
from pathlib import Path

from project import SimulationConfig
from algorithm import run_simulation
from utilities import *


ROOT = Path(__file__).resolve().parent.parent


def read_input(filename):

    parameters = {}

    with open(filename, "r") as file:
        for line in file:

            line = line.strip()

            if not line or line.startswith("#"):
                continue

            key, value = line.split("=", 1)

            parameters[key.strip()] = value.strip()

    return parameters


def main():

    input_file = (
        Path(sys.argv[1]) if len(sys.argv) > 1
        else ROOT / "data" / "sample_input.txt"
    )

    parameters = read_input(input_file)

    config = SimulationConfig(
        frequency_ghz=float(parameters["frequency_ghz"]),
        distance_m=float(parameters["distance_m"]),
        transmit_power_dbm=float(parameters["transmit_power_dbm"]),
        bandwidth_mhz=float(parameters["bandwidth_mhz"]),
        noise_figure_db=float(parameters["noise_figure_db"]),
        modulation=parameters.get("modulation", "QPSK")
    )

    results = run_simulation(config)

    output = f"""
========================================
  5G WIRELESS COMMUNICATION SIMULATOR
========================================

Frequency              : {config.frequency_ghz} GHz
Distance               : {config.distance_m} m
Transmit Power         : {config.transmit_power_dbm} dBm
Bandwidth              : {config.bandwidth_mhz} MHz
Modulation              : {config.modulation}

------------- SIMULATION RESULTS -------------

Path Loss              : {results['path_loss_db']:.2f} dB
Received Power         : {results['received_power_dbm']:.2f} dBm
Noise Power            : {results['noise_power_dbm']:.2f} dBm
Signal-to-Noise Ratio  : {results['snr_db']:.2f} dB
Channel Capacity       : {results['capacity_mbps']:.2f} Mbps
Bit Error Rate         : {results['ber']:.3e}

========================================
"""

    print(output)

    results_dir = ROOT / "results"
    results_dir.mkdir(exist_ok=True)

    output_file = results_dir / "simulation_output.txt"

    output_file.write_text(output)

    print(f"Results saved to: {output_file}")


if __name__ == "__main__":
    main()
