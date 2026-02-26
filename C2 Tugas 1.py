"""
==============================================================
TUGAS 1 - Manajemen Nilai Mahasiswa
Chapter 2 : Struktur Data
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Data Nilai ---
# TODO: Buat list berisi 10 nilai ujian
nilai = [85, 60, 92, 45, 78, 55, 90, 73, 68, 88]


# --- Statistik Dasar (hitung manual, tanpa library) ---
# TODO: Hitung nilai tertinggi, terendah, dan rata-rata
# Hint: gunakan max(), min(), sum(), len()

nilai_tertinggi = max(nilai)
nilai_terendah = min(nilai)
rata_rata = sum(nilai) / len(nilai)


# --- Pengurutan ---
# TODO: Urutkan list dari terkecil ke terbesar
nilai_urut = sorted(nilai)


# --- List Comprehension: Filter Nilai Lulus ---
# TODO: Gunakan list comprehension untuk membuat list nilai >= 70
nilai_lulus = [n for n in nilai if n >= 70]


# --- Hitung Lulus & Tidak Lulus ---
# TODO: Hitung jumlah mahasiswa lulus dan tidak lulus
jumlah_lulus = len(nilai_lulus)
jumlah_tidak_lulus = len(nilai) - jumlah_lulus


# --- Manipulasi List ---
# TODO: Tambahkan 2 nilai baru menggunakan append(), hapus nilai terkecil (remove)
nilai.append(80)
nilai.append(95)
nilai.remove(nilai_terendah)


# --- Output ---
print("===== MANAJEMEN NILAI MAHASISWA =====")
print(f"Data Nilai          : {nilai}")
print(f"Nilai Tertinggi     : {nilai_tertinggi}")
print(f"Nilai Terendah      : {nilai_terendah}")
print(f"Rata-rata           : {rata_rata:.2f}")
print(f"Nilai Terurut       : {nilai_urut}")
print(f"Nilai Lulus (>=70)  : {nilai_lulus}")
print(f"Jumlah Lulus        : {jumlah_lulus}")
print(f"Jumlah Tidak Lulus  : {jumlah_tidak_lulus}")
print("====================================")
