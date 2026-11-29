import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from project import SimulationConfig
from algorithm import (
    calculate_path_loss,
    calculate_received_power,
    calculate_snr,
    calculate_channel_capacity,
    calculate_qpsk_ber,
    run_simulation
)


class Test5GSimulator(unittest.TestCase):

    def setUp(self):

        self.config = SimulationConfig(
            frequency_ghz=3.5,
            distance_m=500,
            transmit_power_dbm=30,
            bandwidth_mhz=100,
            noise_figure_db=7,
            modulation="QPSK"
        )

    def test_path_loss(self):

        result = calculate_path_loss(3.5, 500)

        self.assertAlmostEqual(
            result, 97.30, places=1
        )

    def test_received_power(self):

        result = calculate_received_power(
            30, 97.30
        )

        self.assertAlmostEqual(
            result, -67.30, places=1
        )

    def test_snr(self):

        result = calculate_snr(-67, -87)

        self.assertAlmostEqual(result, 20)

    def test_channel_capacity(self):

        result = calculate_channel_capacity(
            100e6, 20
        )

        self.assertGreater(result, 0)

    def test_ber(self):

        result = calculate_qpsk_ber(10)

        self.assertGreaterEqual(result, 0)
        self.assertLessEqual(result, 0.5)

    def test_complete_simulation(self):

        result = run_simulation(self.config)

        self.assertIn("path_loss_db", result)
        self.assertIn("received_power_dbm", result)
        self.assertIn("noise_power_dbm", result)
        self.assertIn("snr_db", result)
        self.assertIn("capacity_mbps", result)
        self.assertIn("ber", result)

    def test_invalid_frequency(self):

        config = SimulationConfig(
            frequency_ghz=-3.5,
            distance_m=500,
            transmit_power_dbm=30,
            bandwidth_mhz=100,
            noise_figure_db=7
        )

        with self.assertRaises(ValueError):
            run_simulation(config)


if __name__ == "__main__":
    unittest.main()
