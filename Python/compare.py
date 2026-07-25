import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

data_path = Path(__file__).parent.parent / "Data" / "non-inverting_active_low_pass_filter.txt"

with open(data_path, "r", encoding="cp1252") as file:
    lines = file.readlines()


frequency = []
gain_db = []
phase =[]

for line in lines[1:]:
    parts = line.split()
    frequency_value = float(parts[0])

    gain_phase_text = parts[1]
    gain_text, phase_text = gain_phase_text.split(",")

 
    gain_text = gain_text.replace("(", "")
    gain_text = gain_text.replace("dB", "")
    gain_value = float(gain_text)

    phase_text = phase_text.replace("°", "")
    phase_text = phase_text.replace(")", "")
    phase_value = float(phase_text)

    frequency.append(frequency_value)
    gain_db.append(gain_value)
    phase.append(phase_value)

frequency = np.array(frequency)
gain_db = np.array(gain_db)
phase = np.array(phase)

R = 1000
C = 100e-9

fc = 1 / (2 * np.pi * R * C)

Av = 2



theory_gain = Av / np.sqrt(1 + (frequency / fc) ** 2)

theory_gain_db = 20 * np.log10(theory_gain)



plt.semilogx(
    frequency,
    theory_gain_db,
    linewidth=2,
    label="Theory"
)

plt.semilogx(
    frequency,
    gain_db,
    linestyle="--",
    markersize = 3,
    markevery = 25,
    label="LTspice"
)

plt.xlabel("Frequency (Hz)")
plt.ylabel("Gain (dB)")
plt.title("Theoretical vs LTspice Frequency Response")
plt.grid(True, which="both")
plt.legend()


error = np.abs(theory_gain_db - gain_db)

print(f"Maximum error: {np.max(error):.6f} dB")
print(f"Minimum error: {np.min(error):.6f} dB")

output_path = Path(__file__).parent.parent / "Figures"/"09_theory_vs_ltspice.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()