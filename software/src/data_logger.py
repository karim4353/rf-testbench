import csv
from pathlib import Path
from typing import List, Dict, Sequence
import pandas as pd
import matplotlib.pyplot as plt

def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)

def write_csv(path: Path, rows: List[Dict]):
    ensure_dir(path.parent)
    if not rows: return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)
    return path

def plot_xy(path: Path, x: Sequence, y: Sequence, title: str, xlabel: str, ylabel: str):
    ensure_dir(path.parent)
    plt.figure(); plt.plot(x, y); plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel)
    plt.tight_layout(); plt.savefig(path); plt.close(); return path

def save_dataframe_preview(df, name: str):
    try:
        from caas_jupyter_tools import display_dataframe_to_user
        display_dataframe_to_user(name, df)
    except Exception:
        pass
