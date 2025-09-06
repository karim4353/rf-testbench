import argparse, yaml, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT/"software"/"src"))
from data_logger import write_csv, plot_xy
def main(sim: bool):
    cfg = yaml.safe_load(open(ROOT/"software"/"config"/"tests.yaml","r",encoding="utf-8"))
    params = cfg["frequency_drift"]
    rows = []
    for t in params["temperature_c"]:
        drift_ppm = 1.0 * (t - 25)
        actual = params["nominal_hz"] * (1 + drift_ppm*1e-6)
        rows.append({"temperature_c": t, "measured_hz": actual, "drift_ppm": drift_ppm})
    out_csv = ROOT/"results"/"logs"/"frequency_drift.csv"; write_csv(out_csv, rows)
    import pandas as pd; df = pd.DataFrame(rows)
    out_png = ROOT/"results"/"plots"/"frequency_drift.png"
    plot_xy(out_png, df["temperature_c"], df["drift_ppm"], "Frequency Drift vs Temperature", "Temperature (°C)", "Drift (ppm)")
    print(f"Wrote: {out_csv}"); print(f"Wrote: {out_png}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--sim", action="store_true"); args = ap.parse_args(); main(sim=args.sim)
