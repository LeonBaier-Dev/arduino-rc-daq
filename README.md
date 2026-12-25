<<<<<<< HEAD
# arduino-rc-daq

Kleines Messprojekt, um die Ladekurve eines RC-Glieds mit einem ESP32 aufzunehmen und in Python auszuwerten.

## Setup
- ESP32 (ADC, 115200 Baud)
- Widerstand: 1 kΩ
- Kondensator: 10 µF
- Zeitkonstante: τ = R · C = 10 ms

## Aufbau & Ergebnis
![Breadboard-Aufbau](docs/breadboard_setup.jpg)
![RC-Sprungantwort](docs/rc_step_response.png)

## Ordnerstruktur
- `firmware/esp32_rc_step_response/` – ESP32-Sketch (`.ino`)
- `scripts/plot_rc_curve.py` – liest den seriellen Port aus, speichert die CSV und plottet die Kurve
- `data/rc_measurement.csv` – Rohdaten einer Messung
- `docs/` – Plot und Foto vom Aufbau

## Benutzen
1. Sketch aus `firmware/` in der Arduino IDE auf den ESP32 flashen (danach den Seriellen Monitor schließen).
2. Python-Pakete installieren:
   ```bash
   pip install pyserial matplotlib numpy
=======
# Arduino RC-DAQ
Messdatenerfassung und Auswertung der Lade-/Entladekurve eines RC-Glieds mit Arduino und Python.
>>>>>>> 9db375e7e916fb5675c2c1bba1d36cc21841c7cb
