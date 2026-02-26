"""
==========================================================
 TUGAS 2 - Analisis Data Mahasiswa dengan Pandas
 Chapter 5: NumPy & Pandas
==========================================================
"""

import pandas as pd
import numpy as np


def buat_dataframe_mahasiswa(seed=42):
    np.random.seed(seed)

    nama_list = [
        "Ahmad", "Budi", "Citra", "Dewi", "Eko",
        "Fitri", "Gilang", "Hana", "Irfan", "Jasmine",
        "Kamal", "Lina", "Mira", "Naufal", "Olivia",
        "Putra", "Qory", "Rizky", "Sari", "Taufik",
    ]

    jurusan_list = ["Informatika", "Sistem Informasi", "Teknik Elektro"]

    data = {
        "Nama": nama_list,
        "NIM": [f"1058411130{i:02d}" for i in range(1, 21)],
        "Jurusan": np.random.choice(jurusan_list, 20),
        "Semester": np.random.randint(2, 9, 20),
        "IPK": np.round(np.random.uniform(2.0, 4.0, 20), 2),
        "Jenis_Kelamin": np.random.choice(["L", "P"], 20),
    }

    return pd.DataFrame(data)


def info_dasar(df):
    print(f"Shape: {df.shape}")
    print("\nTipe Data:")
    print(df.dtypes)
    print("\nStatistik Deskriptif:")
    print(df.describe())


def filter_ipk_tinggi(df, batas_ipk=3.5):
    return df[df["IPK"] >= batas_ipk]


def filter_jurusan_semester(df, jurusan="Informatika", min_semester=5):
    return df[(df["Jurusan"] == jurusan) & (df["Semester"] >= min_semester)]


def top_mahasiswa(df, n=5):
    return df.sort_values("IPK", ascending=False).head(n)


def statistik_per_jurusan(df):
    return df.groupby("Jurusan")["IPK"].agg(["mean", "min", "max", "count"])


def jumlah_per_gender_jurusan(df):
    return pd.crosstab(df["Jurusan"], df["Jenis_Kelamin"])


def tambah_predikat(df):
    conditions = [
        df["IPK"] >= 3.5,
        df["IPK"] >= 3.0,
        df["IPK"] >= 2.5,
    ]
    choices = ["Cum Laude", "Sangat Memuaskan", "Memuaskan"]

    df["Predikat"] = np.select(conditions, choices, default="Cukup")
    return df


def distribusi_predikat(df):
    return df["Predikat"].value_counts()


# ── Main Program ─────────────────────────────────────
if __name__ == "__main__":

    df = buat_dataframe_mahasiswa()

    print("=" * 60)
    print(" ANALISIS DATA MAHASISWA (Pandas)")
    print("=" * 60)

    print("\n── Info Dasar ──")
    info_dasar(df)

    print("\n── Mahasiswa IPK >= 3.5 ──")
    print(filter_ipk_tinggi(df))

    print("\n── Informatika & Semester >= 5 ──")
    print(filter_jurusan_semester(df))

    print("\n── Top 5 Mahasiswa ──")
    print(top_mahasiswa(df))

    print("\n── Statistik IPK per Jurusan ──")
    print(statistik_per_jurusan(df))

    print("\n── Jumlah per Gender per Jurusan ──")
    print(jumlah_per_gender_jurusan(df))

    df = tambah_predikat(df)

    print("\n── DataFrame dengan Predikat ──")
    print(df[["Nama", "IPK", "Predikat"]])

    print("\n── Distribusi Predikat ──")
    print(distribusi_predikat(df))
