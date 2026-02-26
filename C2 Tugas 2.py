"""
==============================================================
TUGAS 2 - Sistem Data Mahasiswa
Chapter 2 : Struktur Data
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Data Mahasiswa ---
# TODO: Buat dictionary berisi data 5 mahasiswa
mahasiswa = {
    "MHS001": {
        "nama": "Ahmad",
        "jurusan": "Informatika",
        "nilai": {"Algoritma": 85, "Basis Data": 90, "Jaringan": 78}
    },
    "MHS002": {
        "nama": "Budi",
        "jurusan": "Informatika",
        "nilai": {"Algoritma": 88, "Basis Data": 85, "Jaringan": 80}
    },
    "MHS003": {
        "nama": "Citra",
        "jurusan": "Sistem Informasi",
        "nilai": {"Algoritma": 75, "Basis Data": 80, "Jaringan": 70}
    },
    "MHS004": {
        "nama": "Dewi",
        "jurusan": "Teknik Komputer",
        "nilai": {"Algoritma": 90, "Basis Data": 92, "Jaringan": 88}
    },
    "MHS005": {
        "nama": "Eko",
        "jurusan": "Informatika",
        "nilai": {"Algoritma": 65, "Basis Data": 70, "Jaringan": 72}
    }
}


# --- Tampilkan Data dalam Format Tabel ---
# TODO: Tampilkan seluruh data mahasiswa dalam format tabel
print("=========== DATA MAHASISWA ===========")
print(f"{'NIM':<8} | {'Nama':<15} | {'Jurusan':<15} | {'Rata-rata':>10}")
print("-" * 55)

for nim, data in mahasiswa.items():
    rata = sum(data["nilai"].values()) / len(data["nilai"])
    print(f"{nim:<8} | {data['nama']:<15} | {data['jurusan']:<15} | {rata:10.2f}")

print("-" * 55)


# --- Hitung Rata-rata Nilai Setiap Mahasiswa ---
# TODO: Hitung rata-rata nilai setiap mahasiswa
rata_rata_mahasiswa = {}

for nim, data in mahasiswa.items():
    rata_rata_mahasiswa[nim] = sum(data["nilai"].values()) / len(data["nilai"])


# --- Cari Mahasiswa dengan Rata-rata Tertinggi ---
# TODO: Cari dan tampilkan mahasiswa dengan rata-rata tertinggi
nim_tertinggi = max(rata_rata_mahasiswa, key=rata_rata_mahasiswa.get)
data_tertinggi = mahasiswa[nim_tertinggi]

print(f"Mahasiswa dengan rata-rata tertinggi: {data_tertinggi['nama']} ({rata_rata_mahasiswa[nim_tertinggi]:.2f})")


# --- Tambahkan Mahasiswa Baru ---
# TODO: Tambahkan 1 mahasiswa baru ke dictionary
mahasiswa["MHS006"] = {
    "nama": "Fajar Eka Alamsyah",
    "jurusan": "Informatika",
    "nilai": {"Algoritma": 88, "Basis Data": 90, "Jaringan": 85}
}


# --- Dictionary Comprehension ---
# TODO: Buat dict baru {nama: rata_rata_nilai} menggunakan dict comprehension
ringkasan = {
    data["nama"]: sum(data["nilai"].values()) / len(data["nilai"])
    for data in mahasiswa.values()
}

print("Ringkasan Rata-rata Nilai:")
for nama, rata in ringkasan.items():
    print(f"{nama:<20} : {rata:.2f}")
