# prioritas-perbaikan-jalan-rusak

Penentuan prioritas perbaikan jalan rusak: klasifikasi kondisi dari IRI, pembobotan kriteria AHP (dengan uji konsistensi), peringkat TOPSIS, pemilihan paket dengan 0/1 knapsack (PuLP) pada batas anggaran, dan peta prioritas.

## Struktur Proyek

```
prioritas-perbaikan-jalan-rusak/
├── .gitignore
├── requirements.txt
├── data/
│   ├── road_segments.csv
├── src/
│   ├── ahp_topsis.py
│   ├── budget_knapsack.py
│   ├── iri_scoring.py
│   ├── priority_map.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/iri_scoring.py
python src/ahp_topsis.py
python src/budget_knapsack.py
python src/priority_map.py
```

Peta di `peta_prioritas_jalan.png`; daftar prioritas di `prioritas_jalan.csv`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
