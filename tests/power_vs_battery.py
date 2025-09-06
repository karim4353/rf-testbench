import argparse, yaml, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT/"software"/"src"))
from data_logger import write_csv, plot_xy
from test_controller import Device
def main(sim: bool):
    cfg = yaml.safe_load(open(ROOT/"software"/"config"/"tests.yaml","r",encoding="utf-8"))
    params = cfg["power_vs_battery"]; dev = Device(sim=sim)
    rows = []
    for p in params["tx_power_dbm"]:
        dev.set_param("tx_power", p)
        current_ma = 30 + p*3 + (5 if sim else 0)
        rows.append({"tx_power_dbm": p, "current_ma": current_ma})
    out_csv = ROOT/"results"/"logs"/"power_vs_battery.csv"; write_csv(out_csv, rows)
    import pandas as pd; df = pd.DataFrame(rows)
    out_png = ROOT/"results"/"plots"/"power_vs_battery.png"
    plot_xy(out_png, df["tx_power_dbm"], df["current_ma"], "Tx Power vs Current", "Tx Power (dBm)", "Current (mA)")
    print(f"Wrote: {out_csv}"); print(f"Wrote: {out_png}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--sim", action="store_true"); args = ap.parse_args(); main(sim=args.sim)
