"""
==============================================================
TUGAS 3 - Analisis Teks dengan Set
Chapter 2 : Struktur Data
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Data Kalimat ---
# TODO: Definisikan 2 kalimat (minimal 10 kata per kalimat)

kalimat_1 = "Python adalah bahasa pemrograman yang mudah dipelajari dan sangat populer di dunia"
kalimat_2 = "Bahasa Python sering digunakan untuk data science dan pemrograman aplikasi modern"


# --- Konversi ke Set ---
# TODO: Konversi kalimat menjadi set kata unik (lowercase)
# Hint: set(kalimat.lower().split())

kata_set_1 = set(kalimat_1.lower().split())
kata_set_2 = set(kalimat_2.lower().split())


# --- Intersection (kata yang muncul di KEDUA kalimat) ---
# TODO: kata_set_1 & kata_set_2 ATAU kata_set_1.intersection(kata_set_2)

kata_sama = kata_set_1 & kata_set_2


# --- Difference (kata HANYA di kalimat 1) ---
# TODO: kata_set_1 - kata_set_2 ATAU kata_set_1.difference(kata_set_2)

hanya_kalimat_1 = kata_set_1 - kata_set_2


# --- Difference (kata HANYA di kalimat 2) ---
# TODO: kata_set_2 - kata_set_1

hanya_kalimat_2 = kata_set_2 - kata_set_1


# --- Union (SEMUA kata unik dari kedua kalimat) ---
# TODO: kata_set_1 | kata_set_2 ATAU kata_set_1.union(kata_set_2)

semua_kata = kata_set_1 | kata_set_2


# --- Symmetric Difference (kata di SALAH SATU saja) ---
# TODO: kata_set_1 ^ kata_set_2 ATAU kata_set_1.symmetric_difference(kata_set_2)

kata_unik_masing = kata_set_1 ^ kata_set_2


# --- Tampilkan Hasil ---
# TODO: Tampilkan semua hasil operasi set dengan format rapi

print("===== ANALISIS TEKS DENGAN SET =====")
print(f"Kata di kedua kalimat (intersection): {kata_sama}")
print(f"Kata hanya di kalimat 1           : {hanya_kalimat_1}")
print(f"Kata hanya di kalimat 2           : {hanya_kalimat_2}")
print(f"Semua kata unik (union)           : {semua_kata}")
print(f"Kata unik masing-masing           : {kata_unik_masing}")
print(f"Jumlah kata unik total            : {len(semua_kata)}")
print("===================================")
