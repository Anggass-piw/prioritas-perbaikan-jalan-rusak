"""Klasifikasi kondisi jalan dari nilai IRI (International Roughness Index)."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
KONDISI = [("Baik", 0, 4), ("Sedang", 4, 8), ("Rusak Ringan", 8, 12), ("Rusak Berat", 12, 999)]


def load_segments(path=ROOT / "data/road_segments.csv"):
    return pd.read_csv(path)


def classify_iri(iri):
    for label, lo, hi in KONDISI:
        if lo <= iri < hi:
            return label
    return "Rusak Berat"


def score_iri(df=None):
    df = load_segments() if df is None else df.copy()
    df["kondisi"] = df["iri"].apply(classify_iri)
    # skor kerusakan 0-100 (semakin tinggi semakin rusak): IRI 4 -> 0, IRI 16 -> 100
    df["skor_kerusakan"] = ((df["iri"] - 4) / 12 * 100).clip(0, 100).round(1)
    return df


def summary(df=None):
    df = score_iri(df) if df is None or "kondisi" not in df.columns else df
    g = df.groupby("kondisi").agg(segmen=("segment_id", "count"), panjang_km=("panjang_km", "sum"),
                                  rata_iri=("iri", "mean"), biaya_rp=("biaya_perbaikan_rp", "sum")).reindex([k[0] for k in KONDISI]).fillna(0)
    g["panjang_km"] = g["panjang_km"].round(1); g["rata_iri"] = g["rata_iri"].round(2)
    g["persen_panjang"] = (g["panjang_km"] / g["panjang_km"].sum() * 100).round(1)
    return g.reset_index()


if __name__ == "__main__":
    df = score_iri()
    print(summary(df).to_string(index=False))
    print("total panjang (km):", round(float(df["panjang_km"].sum()), 1), "| total biaya perbaikan (miliar Rp):", round(float(df["biaya_perbaikan_rp"].sum()) / 1e9, 1))
