import argparse, yaml, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT/"software"/"src"))
from test_controller import Device
from data_logger import write_csv, plot_xy, save_dataframe_preview
def main(sim: bool):
    cfg = yaml.safe_load(open(ROOT/"software"/"config"/"tests.yaml","r",encoding="utf-8"))
    params = cfg["rssi_vs_attenuation"]; dev = Device(sim=sim)
    rows = []
    for att in params["attenuation_db"]:
        for _ in range(int(params["repeats"])):
            m = dev.measure(); m["rssi"] -= att*0.6; m["atten_db"] = att; rows.append(m)
    out_csv = ROOT/"results"/"logs"/"rssi_vs_attenuation.csv"; write_csv(out_csv, rows)
    import pandas as pd; df = pd.DataFrame(rows); agg = df.groupby("atten_db")["rssi"].mean().reset_index()
    out_png = ROOT/"results"/"plots"/"rssi_vs_attenuation.png"
    plot_xy(out_png, agg["atten_db"], agg["rssi"], "RSSI vs Attenuation", "Attenuation (dB)", "Mean RSSI (dBm)")
    save_dataframe_preview(agg, "RSSI vs Attenuation (mean)")
    print(f"Wrote: {out_csv}"); print(f"Wrote: {out_png}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--sim", action="store_true"); args = ap.parse_args(); main(sim=args.sim)
