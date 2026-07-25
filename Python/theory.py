import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
R = 1000
C = 100e-9

fc = 1/(2*np.pi*R*C)
Av = 2

frequency = np.logspace(1,5,500)
gain = Av/np.sqrt(1+(frequency/fc)**2)
gain_db = 20*np.log10(gain)

plt.semilogx(frequency, gain_db, linewidth = 2, label ="Theory")

plt.grid(True)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Gain (dB)")
plt.title("Theoretical Frequency Response")

plt.axvline(fc,
            color="red",
            linestyle="--",
            label="Cutoff Frequency")
plt.axhline(3.02,
            color="green",
            linestyle="--",
            label="Cutoff Gain")
plt.legend()

output_path = Path(__file__).parent.parent/"Figures"/"theory_response.png"
plt.savefig(output_path,dpi=300, bbox_inches="tight")

plt.show()