# Automated RF Test Bench for IoT Radios

An end-to-end **automated RF test platform** to evaluate radios (LoRa, BLE, Wi‑Fi) with **embedded firmware (C/C++)** and a **Python automation suite**.
It supports tests such as **RSSI vs Attenuation**, **Packet Loss vs Interference**, **Tx Power vs Battery**, **Frequency Drift**, and **BER**.
A **simulation mode** is included so you can run everything without hardware to verify the pipeline.

## Quick Start (Simulation)
```bash
python -m venv .venv
. .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r software/requirements.txt
python tests/rssi_vs_attenuation.py --sim
python stretch/web_dashboard/app.py  # optional dashboard → http://127.0.0.1:5000
```
