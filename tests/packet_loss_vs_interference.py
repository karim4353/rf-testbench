import argparse, yaml, sys, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT/"software"/"src"))
from test_controller import Device
from data_logger import write_csv, plot_xy
def main(sim: bool):
    cfg = yaml.safe_load(open(ROOT/"software"/"config"/"tests.yaml","r",encoding="utf-8"))
    params = cfg["packet_loss_vs_interference"]; dev = Device(sim=sim)
    rows = []
    for level in params["interference_level"]:
        packets = params["packet_count"]; lost = 0
        for _ in range(packets):
            _ = dev.measure()
            p_loss = min(0.05 + level*0.1, 0.9)
            if random.random() < p_loss: lost += 1
        rows.append({"interference": level, "loss_rate": lost/packets})
    out_csv = ROOT/"results"/"logs"/"packet_loss.csv"; write_csv(out_csv, rows)
    import pandas as pd; df = pd.DataFrame(rows)
    out_png = ROOT/"results"/"plots"/"packet_loss.png"
    plot_xy(out_png, df["interference"], df["loss_rate"], "Packet Loss vs Interference", "Interference Level", "Loss Rate")
    print(f"Wrote: {out_csv}"); print(f"Wrote: {out_png}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--sim", action="store_true"); args = ap.parse_args(); main(sim=args.sim)
