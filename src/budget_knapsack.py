"""Pemilihan paket perbaikan jalan dengan 0/1 knapsack (PuLP) pada batas anggaran."""
from pathlib import Path
import pandas as pd
import pulp
from ahp_topsis import rank_segments

ROOT = Path(__file__).resolve().parents[1]


def solve_knapsack(budget_rp=150_000_000_000, df_ranked=None):
    df = rank_segments()[0] if df_ranked is None else df_ranked.copy()
    # nilai manfaat = skor prioritas TOPSIS x 1000 (skala relatif)
    df["nilai_manfaat"] = (df["skor_topsis"] * 1000).round(2)
    prob = pulp.LpProblem("prioritas_jalan", pulp.LpMaximize)
    x = {i: pulp.LpVariable(f"x_{i}", cat="Binary") for i in df.index}
    prob += pulp.lpSum(df.loc[i, "nilai_manfaat"] * x[i] for i in df.index)
    prob += pulp.lpSum(df.loc[i, "biaya_perbaikan_rp"] * x[i] for i in df.index) <= budget_rp
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    chosen = df[[pulp.value(x[i]) > 0.5 for i in df.index]].copy()
    chosen["kumulatif_biaya_rp"] = chosen["biaya_perbaikan_rp"].cumsum()
    total_cost = float(chosen["biaya_perbaikan_rp"].sum())
    total_len = float(chosen["panjang_km"].sum())
    summary = {"status": pulp.LpStatus[prob.status], "budget_rp": float(budget_rp), "terpakai_rp": total_cost,
               "sisa_rp": float(budget_rp) - total_cost, "utilisasi_anggaran_pct": round(total_cost / budget_rp * 100, 2),
               "jumlah_ruas_terpilih": int(len(chosen)), "total_panjang_km": round(total_len, 1),
               "nilai_manfaat": round(float(chosen["nilai_manfaat"].sum()), 2),
               "ruas_rusak_berat_terpilih": int((chosen["kondisi"] == "Rusak Berat").sum())}
    return chosen, summary, df


if __name__ == "__main__":
    chosen, s, df = solve_knapsack()
    print("ringkasan:", {k: (round(v / 1e9, 2) if k in ("budget_rp", "terpakai_rp", "sisa_rp") else v) for k, v in s.items()})
    print(chosen[["segment_id", "ruas", "kondisi", "panjang_km", "skor_topsis", "biaya_perbaikan_rp", "kumulatif_biaya_rp"]].to_string(index=False))
