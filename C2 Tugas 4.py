"""
==============================================================
TUGAS 4 - Tuple untuk Data Koordinat
Chapter 2 : Struktur Data
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Data Koordinat ---
# TODO: Buat list berisi 5 tuple koordinat (x, y)

koordinat = [
    (0, 0),
    (2, 3),
    (4, 1),
    (6, 5),
    (1, 7)
]


# --- Tuple Unpacking ---
# TODO: Tampilkan setiap koordinat menggunakan unpacking

for i, (x, y) in enumerate(koordinat, 1):
    print(f"Titik {i}: x={x}, y={y}")


# --- Fungsi Jarak Euclidean ---
def hitung_jarak(titik_1, titik_2):
    """
    Hitung jarak Euclidean antara dua titik.

    Args:
        titik_1 (tuple): Koordinat titik pertama (x, y).
        titik_2 (tuple): Koordinat titik kedua (x, y).

    Returns:
        float: Jarak antara kedua titik.
    """
    # TODO: Implementasikan rumus Euclidean
    x1, y1 = titik_1
    x2, y2 = titik_2
    d = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5
    return d


# --- Cari Pasangan Titik Terdekat ---
# TODO: Bandingkan semua pasangan titik, cari yang jaraknya paling kecil

jarak_min = float("inf")
pasangan_terdekat = None

for i in range(len(koordinat)):
    for j in range(i + 1, len(koordinat)):
        jarak = hitung_jarak(koordinat[i], koordinat[j])
        if jarak < jarak_min:
            jarak_min = jarak
            pasangan_terdekat = (i, j)

print(f"Pasangan titik terdekat: Titik {pasangan_terdekat[0]+1} dan Titik {pasangan_terdekat[1]+1}")
print(f"Jarak terdekat: {jarak_min:.2f}")


# --- Tuple sebagai Key Dictionary ---
# TODO: Buat dictionary dengan tuple sebagai key

lokasi = {
    (0, 0): "Kampus Unismuh",
    (2, 3): "Perpustakaan",
    (4, 1): "Laboratorium",
    (6, 5): "Kantin",
    (1, 7): "Asrama"
}

print("Data Lokasi:")
for k, v in lokasi.items():
    print(f"{k} : {v}")


# --- Buktikan List Tidak Bisa Jadi Key ---
# TODO: Buktikan menggunakan try-except

try:
    invalid_dict = {[1, 2]: "ini akan error"}
except TypeError as e:
    print(f"Error: {e}")
    print("List tidak bisa menjadi key dictionary karena mutable!")
