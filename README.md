# prioritas-perbaikan-jalan-rusak

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Penentuan prioritas perbaikan jalan rusak: klasifikasi kondisi dari IRI, pembobotan kriteria AHP (dengan uji konsistensi), peringkat TOPSIS, pemilihan paket dengan 0/1 knapsack (PuLP) pada batas anggaran, dan peta prioritas.

![Preview prioritas-perbaikan-jalan-rusak](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
