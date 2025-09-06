import argparse, yaml, sys, numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT/"software"/"src"))
from data_logger import write_csv, plot_xy
def qfunc(x):
    from math import erfc
    return 0.5*erfc(x/np.sqrt(2))
def ber_bpsk_awgn(snr_db):
    snr_lin = 10**(snr_db/10.0); return qfunc(np.sqrt(2*snr_lin))
def main(sim: bool):
    cfg = yaml.safe_load(open(ROOT/"software"/"config"/"tests.yaml","r",encoding="utf-8"))
    params = cfg["ber_testing"]
    rows = [{"snr_db": snr, "ber": float(ber_bpsk_awgn(snr))} for snr in params["snr_db"]]
    out_csv = ROOT/"results"/"logs"/"ber_testing.csv"; write_csv(out_csv, rows)
    import pandas as pd; df = pd.DataFrame(rows)
    out_png = ROOT/"results"/"plots"/"ber_testing.png"
    plot_xy(out_png, df["snr_db"], df["ber"], "BER vs SNR (BPSK, AWGN)", "SNR (dB)", "BER")
    print(f"Wrote: {out_csv}"); print(f"Wrote: {out_png}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--sim", action="store_true"); args = ap.parse_args(); main(sim=args.sim)
