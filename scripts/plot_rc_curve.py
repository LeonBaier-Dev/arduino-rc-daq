import serial
import csv
import os
import numpy as np
import matplotlib.pyplot as plt

PORT = "COM7"
BAUD = 115200
R = 1000.0
C = 10e-6
TAU_MS = R * C * 1000.0
U0 = 3.3

os.makedirs("data", exist_ok=True)
os.makedirs("../scripts/docs", exist_ok=True)

ser = serial.Serial(PORT, BAUD, timeout=5)
times, voltages = [], []

print("Warte auf den Start einer neuen Messreihe...")
while True:
    line = ser.readline().decode("utf-8", errors="ignore").strip()
    if "," not in line or line.startswith("Zeit"):
        continue
    try:
        t_str, v_str = line.split(",")
        t, v = float(t_str), float(v_str)
    except ValueError:
        continue

    if len(times) == 0 and t > 2:
        continue
    if len(times) > 10 and t < times[-1]:
        break

    times.append(t)
    voltages.append(v)

ser.close()

with open("../data/rc_measurement.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Zeit_ms", "Spannung_V"])
    writer.writerows(zip(times, voltages))

t_theo = np.linspace(0, max(times), 300)
u_theo = U0 * (1 - np.exp(-t_theo / TAU_MS))

plt.figure(figsize=(8, 5))
plt.plot(t_theo, u_theo, label=f"Theorie: τ = {TAU_MS:.1f} ms", linestyle="--", color="tab:red")
plt.scatter(times, voltages, label="Messwerte (ESP32 ADC)", color="tab:blue", s=25)
plt.axvline(TAU_MS, color="gray", linestyle=":", label=f"t = τ ({0.632 * U0:.2f} V)")

plt.title("RC-Sprungantwort (R = 1 kΩ, C = 10 µF)")
plt.xlabel("Zeit t [ms]")
plt.ylabel("Kondensatorspannung U_C [V]")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("../docs/rc_step_response.png", dpi=200)
plt.show()