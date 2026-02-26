"""
==============================================================
TUGAS 4 - Menghitung Luas & Keliling Bangun Datar
Chapter 1 : Dasar Python
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Konstanta ---
PI = 3.14159

# --- Dimensi Bangun Datar ---
# TODO: Deklarasikan variabel dimensi untuk setiap bangun

# Persegi
sisi_persegi = 5

# Persegi Panjang
panjang = 8
lebar = 5

# Lingkaran
jari_jari = 5

# Segitiga (sama sisi)
alas = 6
tinggi = 8
sisi_seg = 8


# --- Perhitungan Luas & Keliling ---

# Persegi
luas_persegi = sisi_persegi * sisi_persegi
keliling_persegi = 4 * sisi_persegi

# Persegi Panjang
luas_pp = panjang * lebar
keliling_pp = 2 * (panjang + lebar)

# Lingkaran
luas_lingkaran = PI * jari_jari * jari_jari
keliling_lingkaran = 2 * PI * jari_jari

# Segitiga
luas_segitiga = 0.5 * alas * tinggi
keliling_segitiga = 3 * sisi_seg


# --- Total Luas ---
total_luas = 0
total_luas += luas_persegi
total_luas += luas_pp
total_luas += luas_lingkaran
total_luas += luas_segitiga


# --- Output Tabel ---
print("========== LUAS & KELILING BANGUN DATAR ==========")
print(f"{'Bangun':<18} | {'Luas':>10} | {'Keliling':>10}")
print("-" * 50)
print(f"{'Persegi':<18} | {luas_persegi:10.2f} | {keliling_persegi:10.2f}")
print(f"{'Persegi Panjang':<18} | {luas_pp:10.2f} | {keliling_pp:10.2f}")
print(f"{'Lingkaran':<18} | {luas_lingkaran:10.2f} | {keliling_lingkaran:10.2f}")
print(f"{'Segitiga':<18} | {luas_segitiga:10.2f} | {keliling_segitiga:10.2f}")
print("-" * 50)
print(f"{'Total Luas':<18} | {total_luas:10.2f}")
print("=" * 50)
