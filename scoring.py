# scoring.py
import numpy as np
import pandas as pd

FEATURES = [
    "lead_id",
    "email_open_rate",     # 0..1
    "email_click_rate",    # 0..1
    "visits_7d",           # 0..+
    "visited_pricing",     # 0/1
    "requested_demo",      # 0/1
    "last_interaction_days" # 0..+
]

def _clip(v, lo, hi):
    return max(lo, min(hi, v))

def score_row(row: pd.Series) -> float:
    # ambil nilai aman (isi 0 kalau NaN)
    open_rate = float(row.get("email_open_rate", 0) or 0)
    click_rate = float(row.get("email_click_rate", 0) or 0)
    visits_7d = float(row.get("visits_7d", 0) or 0)
    visited_pricing = int(row.get("visited_pricing", 0) or 0)
    requested_demo = int(row.get("requested_demo", 0) or 0)
    last_days = float(row.get("last_interaction_days", 999) or 999)

    # batasan dasar
    open_rate = _clip(open_rate, 0, 1)
    click_rate = _clip(click_rate, 0, 1)
    visits_7d_c = _clip(visits_7d, 0, 10)  # cap biar ga meledak
    last_days_c = _clip(last_days, 0, 30)  # penalti max 30 hari

    raw = (
        open_rate * 20.0 +
        click_rate * 35.0 +
        visits_7d_c * 3.0 +
        visited_pricing * 15.0 +
        requested_demo * 25.0 -
        last_days_c * 0.8
    )

    # normalisasi ke 0..100
    score = _clip(raw, 0, 100)
    return round(score, 2)

def label_from_score(score: float) -> str:
    if score >= 70: return "Hot"
    if score >= 40: return "Warm"
    return "Cold"

def apply_scoring(df: pd.DataFrame) -> pd.DataFrame:
    # pastikan kolom minimal ada; buat jika hilang
    for col in FEATURES:
        if col not in df.columns:
            df[col] = 0
    out = df.copy()
    out["score"] = out.apply(score_row, axis=1)
    out["label"] = out["score"].apply(label_from_score)
    return out
