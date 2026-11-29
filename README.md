# 5G Wireless Communication Simulator

## Description
The 5G Wireless Communication Simulator is a Python-based project designed to analyze basic wireless communication link performance. It calculates free-space path loss, received signal power, thermal noise, Signal-to-Noise Ratio (SNR), channel capacity, and theoretical QPSK Bit Error Rate (BER).

## Features
- Free-space path loss calculation.
- Received signal power estimation.
- Thermal noise power calculation.
- Signal-to-Noise Ratio analysis.
- Shannon channel capacity estimation.
- QPSK Bit Error Rate calculation.
- Automatic simulation result generation.

## Technologies Used
- Programming Language: Python
- Concepts: 5G Wireless Communication, Digital Communication, QPSK, SNR, BER
- Libraries: Math, Dataclasses, Pathlib, Unittest
- Tools: VS Code, Git, GitHub

## Repository Structure
```text
5G-Wireless-Communication-Simulator/
│
├── src/
│   ├── main.py
│   ├── algorithm.py
│   ├── utilities.py
│   └── project.py
│
├── tests/
│   └── test_project.py
│
├── data/
│   ├── sample_input.txt
│   └── sample_output.txt
│
├── docs/
│   └── working_principle.md
├── README.md
└── LICENSE

## Working Principle

1. Accept wireless communication parameters.
2. Calculate free-space path loss.
3. Estimate received signal power.
4. Calculate thermal noise power.
5. Determine the signal-to-noise ratio.
6. Estimate theoretical channel capacity.
7. Calculate theoretical QPSK bit error rate.
8. Generate and store simulation results.

## Sample Input
```text
frequency_ghz=3.5
distance_m=500
transmit_power_dbm=30
bandwidth_mhz=100
noise_figure_db=7
modulation=QPSK
```

## Sample Output
```text
Frequency              : 3.5 GHz
Distance               : 500.0 m
Transmit Power         : 30.0 dBm
Bandwidth              : 100.0 MHz
Modulation              : QPSK

Path Loss              : 97.30 dB
Received Power         : -67.30 dBm
Noise Power            : -87.00 dBm
Signal-to-Noise Ratio  : 19.70 dB
Channel Capacity       : 655.87 Mbps
Bit Error Rate         : 9.039e-43
```

## Applications
1. Educational study of 5G wireless communication.
2. Wireless link performance analysis.
3. Understanding signal propagation and path loss.
4. Studying SNR and BER characteristics.
5. Exploring theoretical channel capacity.

## Scope
- Simulates basic 5G wireless link parameters using mathematical models and evaluates the effects of frequency, distance, transmit power, and bandwidth.
- Provides theoretical performance analysis through path loss, received power, SNR, channel capacity, and QPSK BER calculations.

## Limitations
1. Uses a simplified free-space propagation model.
2. Does not implement complete 3GPP 5G NR protocols.
3. Supports only QPSK modulation.
4. Does not simulate real-time hardware or radio-frequency transmission.
5. Does not include advanced fading, interference, or MIMO channel models.

## How to Run

### Step 1: Clone the repository
```bash
git clone https://github.com/your-username/5G-Wireless-Communication-Simulator.git
```

### Step 2: Open the project directory
```bash
cd 5G-Wireless-Communication-Simulator
```

### Step 3: Run the simulator
```bash
python src/main.py
```

### Step 4: Run the testbench
```bash
python -m unittest discover -s tests -v
```

### Step 5: View results
Check the `results/simulation_output.txt` file.

## Author 
Sainath Reedy

## Language
Python Programming language

## Domain
Electronics and Communication Engineering(ECE)

## License
Released under the MIT License.see LICENSE
