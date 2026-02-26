"""
==============================================================
TUGAS 1 - Sistem Penilaian Akademik
Chapter 3 : Control Flow & Fungsi
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Fungsi Hitung Grade ---
def hitung_grade(nilai):
    """
    Menentukan grade berdasarkan nilai angka (0-100).

    Args:
        nilai (int): Nilai angka mahasiswa (0-100).

    Returns:
        tuple: (grade, keterangan) misal ("A", "Sangat Baik")
    """
    if 90 <= nilai <= 100:
        return "A", "Sangat Baik"
    elif 80 <= nilai <= 89:
        return "B", "Baik"
    elif 70 <= nilai <= 79:
        return "C", "Cukup"
    elif 60 <= nilai <= 69:
        return "D", "Kurang"
    else:
        return "E", "Sangat Kurang"


# --- Fungsi Status Kelulusan ---
def status_kelulusan(grade):
    """
    Menentukan status kelulusan berdasarkan grade.

    Args:
        grade (str): Grade mahasiswa (A/B/C/D/E).

    Returns:
        str: "LULUS" jika A/B/C, "TIDAK LULUS" jika D/E.
    """
    return "LULUS" if grade in ["A", "B", "C"] else "TIDAK LULUS"


# --- Data Mahasiswa ---
# TODO: Buat list of tuple berisi 10 mahasiswa (nama, nilai)

data_mahasiswa = [
    ("Ahmad", 85),
    ("Budi", 72),
    ("Citra", 90),
    ("Dewi", 67),
    ("Eko", 55),
    ("Fajar", 78),
    ("Gita", 88),
    ("Hani", 95),
    ("Indra", 60),
    ("Khadafi", 82)
]


# --- Proses & Tampilkan ---
print("=" * 70)
print(f"{'No':>2} | {'Nama':<18} | {'Nilai':>5} | {'Grade':>5} | {'Keterangan':<14} | {'Status':<12}")
print("=" * 70)

jumlah_lulus = 0
jumlah_tidak_lulus = 0

for i, (nama, nilai) in enumerate(data_mahasiswa, 1):
    grade, keterangan = hitung_grade(nilai)
    status = status_kelulusan(grade)

    jumlah_lulus += 1 if status == "LULUS" else 0
    jumlah_tidak_lulus += 1 if status == "TIDAK LULUS" else 0

    print(f"{i:>2} | {nama:<18} | {nilai:>5} | {grade:>5} | {keterangan:<14} | {status:<12}")

print("=" * 70)


# --- Statistik ---
total_mahasiswa = len(data_mahasiswa)
persen_lulus = jumlah_lulus / total_mahasiswa * 100
persen_tidak_lulus = jumlah_tidak_lulus / total_mahasiswa * 100

print(f"Lulus       : {jumlah_lulus} mahasiswa ({persen_lulus:.1f}%)")
print(f"Tidak Lulus : {jumlah_tidak_lulus} mahasiswa ({persen_tidak_lulus:.1f}%)")
