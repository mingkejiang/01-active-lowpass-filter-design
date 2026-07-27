
# Active Low-Pass Filter Design, Simulation, and Theoretical Analysis

<p align="center">
  <img src="Figures/08_non_inverting_active_low_pass_bode_plot.png" width="800">
</p>

> A first-order active low-pass filter designed in LTspice and verified through theoretical calculations, AC/transient simulations, and Python analysis.

## Project Highlights

- Designed a first-order active low-pass filter with a passband gain of **6.02 dB**.
- Achieved a theoretical and simulated cutoff frequency of approximately **1.59 kHz**.
- Verified circuit performance through LTspice AC and transient simulations.
- Developed Python scripts to compare theoretical and simulated responses.


---

## Project Overview

This project demonstrates the complete design workflow of a first-order active low-pass filter. Beginning with theoretical analysis, the filter was designed to meet a target cutoff frequency, implemented in LTspice, and evaluated through AC and transient simulations. Python was then used to visualize and verify the theoretical frequency response.

The project focuses on understanding analog filter behavior, frequency response, and engineering analysis while developing professional simulation and documentation skills.

Although hardware validation was originally planned, experimental measurements were not completed due to limited access to laboratory equipment. Future work will include breadboard implementation and oscilloscope verification.

---

## Design Specifications

| Parameter | Value |
|-----------|------:|
| Filter Type | First-Order Active Low-Pass |
| Amplifier Configuration | Non-Inverting |
| Passband Gain | **6.02 dB (2 V/V)** |
| Resistor | **1 kΩ** |
| Capacitor | **100 nF** |
| Theoretical Cutoff Frequency | **1.59 kHz** |
| Simulation Software | LTspice |
| Programming Language | Python |
| Python Libraries | NumPy, Matplotlib |

---

## Project Objectives

- Design a first-order active low-pass filter using circuit theory.
- Calculate the theoretical cutoff frequency.
- Simulate circuit performance using LTspice.
- Analyze frequency response through AC analysis.
- Observe time-domain behavior using transient analysis.
- Verify theoretical predictions using Python.
- Practice professional engineering documentation.

---

## Software and Tools

### Simulation

- LTspice 

### Programming

- Python 
- NumPy
- Matplotlib

### Development Environment

- Visual Studio Code

---

## Background Theory

A low-pass filter allows low-frequency signals to pass while attenuating higher-frequency components. Compared with passive filters, an active low-pass filter uses an operational amplifier to provide gain while maintaining the desired frequency response.

The cutoff frequency is defined as the frequency where the output magnitude decreases by 3 dB from the passband gain.

The theoretical cutoff frequency is calculated using

\[
f_c=\frac{1}{2\pi RC}
\]

where

- **R = 1 kΩ**
- **C = 100 nF**

Resulting in a theoretical cutoff frequency of

**fc = 1.59 kHz**

---

## Circuit Design

The circuit was implemented as a first-order non-inverting active low-pass filter in LTspice.

Design considerations included

- Desired cutoff frequency
- Stable passband gain
- First-order roll-off
- Agreement between theoretical and simulated performance

### Circuit Schematic

**Figure 1.** LTspice schematic of the first-order active low-pass filter.

![Circuit Schematic](Figures/schematic.png)

---

## LTspice Simulation

### AC Analysis

An AC sweep was performed to evaluate the frequency response of the filter.

### Simulation Parameters

| Parameter | Value |
|-----------|------:|
| Frequency Sweep | 10 Hz – 1 MHz (100 points/decade) |
| Passband Gain | 6.02 dB (2 V/V) |
| Simulated Cutoff Frequency | ≈ 1.59 kHz |
| Roll-Off | −20 dB/decade |

The simulation demonstrates the expected behavior of a first-order low-pass filter. The gain remains nearly constant throughout the passband before decreasing near the cutoff frequency. Beyond the cutoff frequency, the response approaches the theoretical roll-off of a first-order filter.

### AC Response

**Figure 2.** AC frequency response obtained from LTspice.

![AC Response](Figures/08_non_inverting_active_low_pass_bode_plot.png)

---

## Transient Analysis

Transient simulation was performed using a sinusoidal input signal to observe the time-domain response.

### Simulation Parameters

| Parameter | Value |
|-----------|------:|
| Input Signal | Sine Wave |
| Input Frequency | 100 Hz |
| Input Amplitude | 1.0 V (Peak) |
| Output Amplitude | 2.0 V (Peak) |

The transient response shows that the output closely follows the input signal at low frequencies while becoming attenuated as the operating frequency approaches the cutoff frequency.

### Transient Response

**Figure 3.** Transient response with a 100 Hz sinusoidal input.

![Transient Response](Figures/07_active_low_pass_transient_100Hz.png)


---

## Python Analysis

Python was used to calculate the theoretical frequency response of the filter and generate comparison plots.

The analysis was implemented using NumPy for numerical calculations and Matplotlib for visualization.

### Python Analysis Summary

| Parameter | Value |
|-----------|------:|
| Frequency Points | 500 |
| Frequency Range | 10 Hz – 1 MHz |
| Maximum Gain | 6.02 dB (2 V/V) |

The Python-generated frequency response closely matches the theoretical prediction and provides an additional verification of the circuit design.

### Python Plot

**Figure 4.** Comparison of theoretical and simulated frequency responses.

![Python Plot](Figures/09_theory_vs_ltspice.png)

---

## Results

| Parameter | Theory | LTspice | Difference |
|-----------|--------:|---------:|-----------:|
| Cutoff Frequency | 1.59 kHz | 1.59 kHz | < 1% |
| Passband Gain | 6.02 dB | 6.02 dB | 0% |
| Roll-Off | −20 dB/decade | −20 dB/decade | 0% |

The LTspice simulation closely matches the theoretical analysis. The simulated cutoff frequency is approximately **1.59 kHz**, with a passband gain of **6.02 dB (2 V/V)**. The circuit also exhibits the expected **−20 dB/decade** roll-off, confirming the correct behavior of a first-order active low-pass filter.

---

## Discussion

## Discussion

The theoretical calculations, LTspice simulations, and Python analysis are in close agreement, confirming the expected performance of the filter. This project demonstrates the complete engineering workflow from circuit analysis to simulation and numerical verification.

Hardware implementation and experimental validation remain part of future work.

---

## Repository Structure

```text
PROJECT1_ACTIVE_LOWPASS_FILTER/

├── README.md
├── calculations/
├── Data/
├── Figures/
├── ltspice/
└── Python/
```

## Future Improvements

- Build and test the circuit on a breadboard.
- Perform oscilloscope and function generator measurements.
- Compare theoretical, simulated, and measured frequency responses.
- Investigate the effects of component tolerances.
- Extend the project with PCB implementation.

---

## Skills Demonstrated

### Analog Circuit Design

- Active low-pass filter design
- Operational amplifier applications
- Frequency response analysis

### Circuit Simulation

- LTspice schematic capture
- AC analysis
- Transient analysis

### Programming

- Python
- NumPy
- Matplotlib

### Engineering

- Circuit analysis
- Data visualization
- Technical documentation

---

## Key Takeaways

This project strengthened my understanding of analog filter design and frequency response analysis while providing hands-on experience with LTspice simulation and Python-based engineering analysis. It also reinforced the importance of documenting engineering work in a clear and structured manner.