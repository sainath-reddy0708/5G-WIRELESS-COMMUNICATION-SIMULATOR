from dataclasses import dataclass


@dataclass
class SimulationConfig:
    frequency_ghz: float
    distance_m: float
    transmit_power_dbm: float
    bandwidth_mhz: float
    noise_figure_db: float
    modulation: str = "QPSK"

    def validate(self):
        if self.frequency_ghz <= 0:
            raise ValueError("Frequency must be positive.")

        if self.distance_m <= 0:
            raise ValueError("Distance must be positive.")

        if self.bandwidth_mhz <= 0:
            raise ValueError("Bandwidth must be positive.")

        if self.noise_figure_db < 0:
            raise ValueError("Noise figure cannot be negative.")

        if self.modulation.upper() != "QPSK":
            raise ValueError("Only QPSK modulation is supported.")
