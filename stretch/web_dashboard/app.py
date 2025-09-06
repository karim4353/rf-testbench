from flask import Flask, render_template, send_from_directory
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "results" / "logs"
PLOTS = ROOT / "results" / "plots"
app = Flask(__name__)
@app.route("/")
def index():
    csvs = sorted(RESULTS.glob("*.csv"))
    tables = []
    for p in csvs:
        try:
            df = pd.read_csv(p)
            tables.append({"name": p.name, "head_html": df.head().to_html(index=False)})
        except Exception as e:
            tables.append({"name": p.name, "head_html": f"<em>Failed to load: {e}</em>"})
    plot_paths = [pp.name for pp in sorted(PLOTS.glob("*.png"))]
    return render_template("index.html", tables=tables, plots=plot_paths)
@app.route("/plots/<name>")
def plots(name):
    return send_from_directory(PLOTS, name)
if __name__ == "__main__":
    app.run(debug=True)
