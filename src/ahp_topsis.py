"""Prioritas ruas jalan: bobot kriteria AHP dan peringkat TOPSIS."""
from pathlib import Path
import numpy as np
import pandas as pd
from iri_scoring import load_segments, score_iri

ROOT = Path(__file__).resolve().parents[1]
CRITERIA = ["iri", "biaya_perbaikan_rp", "volume_lhr", "akses_fasilitas", "dampak_ekonomi"]
COST_CRITERIA = {"iri", "biaya_perbaikan_rp"}
# Matriks perbandingan berpasangan Saaty (baris/kolom sesuai CRITERIA)
PAIRWISE = np.array([
    [1, 2, 3, 2, 2],
    [1 / 2, 1, 2, 1, 1],
    [1 / 3, 1 / 2, 1, 1 / 2, 1 / 2],
    [1 / 2, 1, 2, 1, 1],
    [1 / 2, 1, 2, 1, 1],
], dtype=float)
RANDOM_INDEX = {1: 0.0, 2: 0.0, 3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45, 10: 1.49}


def ahp_weights(matrix=PAIRWISE):
    n = matrix.shape[0]
    vals, vecs = np.linalg.eig(matrix)
    idx = int(np.argmax(vals.real))
    w = np.abs(vecs[:, idx].real); w = w / w.sum()
    lambda_max = float(vals[idx].real)
    ci = (lambda_max - n) / (n - 1)
    cr = ci / RANDOM_INDEX[n] if RANDOM_INDEX[n] > 0 else 0.0
    return w, {"lambda_max": round(lambda_max, 4), "ci": round(ci, 4), "cr": round(cr, 4), "konsisten": bool(cr <= 0.1)}


def topsis(df, weights, criteria=CRITERIA, cost_criteria=COST_CRITERIA):
    X = df[criteria].to_numpy(dtype=float)
    norm = np.sqrt((X ** 2).sum(axis=0))
    R = X / np.where(norm == 0, 1, norm)
    V = R * weights
    ideal_best = np.array([V[:, j].min() if criteria[j] in cost_criteria else V[:, j].max() for j in range(len(criteria))])
    ideal_worst = np.array([V[:, j].max() if criteria[j] in cost_criteria else V[:, j].min() for j in range(len(criteria))])
    d_best = np.sqrt(((V - ideal_best) ** 2).sum(axis=1))
    d_worst = np.sqrt(((V - ideal_worst) ** 2).sum(axis=1))
    score = d_worst / (d_best + d_worst)
    out = df.copy()
    out["skor_topsis"] = np.round(score, 4)
    out["peringkat"] = out["skor_topsis"].rank(ascending=False, method="min").astype(int)
    return out.sort_values("peringkat").reset_index(drop=True)


def rank_segments(df=None):
    df = score_iri(load_segments() if df is None else df)
    weights, consistency = ahp_weights()
    ranked = topsis(df, weights)
    return ranked, weights, consistency


if __name__ == "__main__":
    ranked, w, c = rank_segments()
    print("bobot AHP:", {k: round(float(v), 3) for k, v in zip(CRITERIA, w)}, "| CR:", c["cr"], "| konsisten:", c["konsisten"])
    print(ranked[["peringkat", "segment_id", "ruas", "kondisi", "iri", "volume_lhr", "skor_topsis", "biaya_perbaikan_rp"]].head(10).to_string(index=False))
