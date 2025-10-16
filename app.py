# app.py
from flask import Flask, render_template, request, redirect, url_for, send_file, flash
import pandas as pd
from io import BytesIO
from scoring import apply_scoring
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret")

# Simpan hasil terakhir di memori (sederhana)
LAST_RESULT = None

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    global LAST_RESULT
    f = request.files.get("file")
    if not f:
        flash("File tidak ditemukan.")
        return redirect(url_for("index"))
    try:
        df = pd.read_csv(f)
    except Exception:
        f.seek(0)
        try:
            df = pd.read_excel(f)
        except Exception as e:
            flash(f"Format tidak didukung: {e}")
            return redirect(url_for("index"))

    result = apply_scoring(df)
    LAST_RESULT = result
    # ringkas untuk kartu KPI
    kpi = {
        "hot": int((result["label"]=="Hot").sum()),
        "warm": int((result["label"]=="Warm").sum()),
        "cold": int((result["label"]=="Cold").sum()),
        "avg_score": float(result["score"].mean().round(2)),
    }
    # data chart distribusi
    hist = pd.cut(result["score"], bins=[0,20,40,60,80,100], include_lowest=True).value_counts().sort_index()
    chart_labels = [str(interval) for interval in hist.index]
    chart_values = hist.values.tolist()

    # top 20 leads
    top_rows = result.sort_values("score", ascending=False).head(20)
    table_cols = ["lead_id","email_open_rate","email_click_rate","visits_7d","visited_pricing","requested_demo","last_interaction_days","score","label"]
    table = top_rows[table_cols].to_dict(orient="records")

    return render_template("results.html",
                           kpi=kpi,
                           chart_labels=chart_labels,
                           chart_values=chart_values,
                           table=table)

@app.route("/download", methods=["GET"])
def download():
    global LAST_RESULT
    if LAST_RESULT is None:
        flash("Belum ada hasil untuk diunduh.")
        return redirect(url_for("index"))
    buffer = BytesIO()
    LAST_RESULT.to_csv(buffer, index=False)
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="lead_scores.csv", mimetype="text/csv")

if __name__ == "__main__":
    app.run(debug=True)
