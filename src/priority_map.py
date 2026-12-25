"""Peta prioritas perbaikan jalan berdasarkan skor TOPSIS dan kondisi IRI."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from budget_knapsack import solve_knapsack

ROOT = Path(__file__).resolve().parents[1]
COLORS = {"Baik": "#2e7d32", "Sedang": "#f9a825", "Rusak Ringan": "#ef6c00", "Rusak Berat": "#c62828"}


def main(out_png=ROOT / "peta_prioritas_jalan.png", out_csv=ROOT / "prioritas_jalan.csv"):
    chosen, s, ranked = solve_knapsack()
    chosen_ids = set(chosen["segment_id"])
    ranked.to_csv(out_csv, index=False)
    fig, ax = plt.subplots(figsize=(10, 8))
    for kondisi, g in ranked.groupby("kondisi"):
        ax.scatter(g["lon"], g["lat"], s=g["panjang_km"] * 22, color=COLORS.get(kondisi, "#9e9e9e"), alpha=0.75,
                   edgecolor="black", label=f"{kondisi} ({len(g)})")
    sel = ranked[ranked["segment_id"].isin(chosen_ids)]
    ax.scatter(sel["lon"], sel["lat"], s=sel["panjang_km"] * 22 + 90, facecolors="none", edgecolors="#1565c0", lw=2.2, label="terpilih dalam anggaran")
    for _, r in ranked.head(6).iterrows():
        ax.annotate(f"#{int(r['peringkat'])} {r['ruas']}", (r["lon"], r["lat"]), xytext=(5, 5), textcoords="offset points", fontsize=7)
    ax.set_title(f"Peta Prioritas Perbaikan Jalan - {s['jumlah_ruas_terpilih']} ruas terpilih, Rp {s['terpakai_rp']/1e9:.1f} M dari Rp {s['budget_rp']/1e9:.0f} M")
    ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="best")
    fig.tight_layout(); fig.savefig(out_png, dpi=120); plt.close(fig)
    print("ruas terpilih:", s["jumlah_ruas_terpilih"], "| panjang:", s["total_panjang_km"], "km | biaya: Rp", round(s["terpakai_rp"] / 1e9, 1), "miliar | utilisasi:", s["utilisasi_anggaran_pct"], "%")
    print("prioritas teratas:", chosen["ruas"].head(5).tolist())
    print("peta:", out_png, "| csv:", out_csv)


if __name__ == "__main__":
    main()
