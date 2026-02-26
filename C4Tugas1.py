"""
==============================================================
TUGAS 1 - Sistem Perpustakaan
Chapter 4 : Object-Oriented Programming
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""


class Buku:
    """Representasi sebuah buku di perpustakaan."""

    def __init__(self, judul, penulis, tahun, isbn):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun
        self.isbn = isbn
        self.tersedia = True

    def __str__(self):
        status = "Tersedia" if self.tersedia else "Dipinjam"
        return f"{self.judul} oleh {self.penulis} ({self.tahun}) [{status}]"

    def __repr__(self):
        return f"Buku('{self.judul}', '{self.penulis}', {self.tahun}, '{self.isbn}')"


class Perpustakaan:
    """Sistem manajemen perpustakaan sederhana."""

    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = []

    def tambah_buku(self, buku):
        for b in self.daftar_buku:
            if b.isbn == buku.isbn:
                print(f"ISBN {buku.isbn} sudah ada!")
                return
        self.daftar_buku.append(buku)

    def cari_buku(self, kata_kunci):
        kata_kunci = kata_kunci.lower()
        return [
            b for b in self.daftar_buku
            if kata_kunci in b.judul.lower()
            or kata_kunci in b.penulis.lower()
        ]

    def pinjam_buku(self, isbn):
        for b in self.daftar_buku:
            if b.isbn == isbn:
                if b.tersedia:
                    b.tersedia = False
                    return f"Buku '{b.judul}' berhasil dipinjam."
                return f"Buku '{b.judul}' sedang dipinjam."
        return "Buku tidak ditemukan."

    def kembalikan_buku(self, isbn):
        for b in self.daftar_buku:
            if b.isbn == isbn:
                if not b.tersedia:
                    b.tersedia = True
                    return f"Buku '{b.judul}' berhasil dikembalikan."
                return f"Buku '{b.judul}' sudah tersedia."
        return "Buku tidak ditemukan."

    def tampilkan_semua(self):
        print("=" * 70)
        print(f"{'No':>2} | {'Judul':<20} | {'Penulis':<15} | {'Tahun':>5} | Status")
        print("=" * 70)
        for i, b in enumerate(self.daftar_buku, 1):
            status = "Tersedia" if b.tersedia else "Dipinjam"
            print(f"{i:>2} | {b.judul:<20} | {b.penulis:<15} | {b.tahun:>5} | {status}")
        print("=" * 70)


# --- Demonstrasi ---
if __name__ == "__main__":

    buku1 = Buku("Python Dasar", "Guido van Rossum", 2023, "978-001")
    buku2 = Buku("Data Science dengan Python", "Jake VanderPlas", 2022, "978-002")
    buku3 = Buku("Machine Learning", "Andrew Ng", 2021, "978-003")
    buku4 = Buku("Algoritma & Pemrograman", "Thomas Cormen", 2020, "978-004")
    buku5 = Buku("Artificial Intelligence", "Stuart Russell", 2019, "978-005")

    perpus = Perpustakaan("Perpustakaan Unismuh Makassar")

    for buku in [buku1, buku2, buku3, buku4, buku5]:
        perpus.tambah_buku(buku)

    print("\n=== DAFTAR BUKU ===")
    perpus.tampilkan_semua()

    print("\n=== CARI BUKU: 'python' ===")
    hasil = perpus.cari_buku("python")
    for b in hasil:
        print("-", b)

    print("\n=== PINJAM BUKU ===")
    print(perpus.pinjam_buku("978-001"))
    print(perpus.pinjam_buku("978-001"))

    print("\n=== SETELAH PEMINJAMAN ===")
    perpus.tampilkan_semua()

    print("\n=== KEMBALIKAN BUKU ===")
    print(perpus.kembalikan_buku("978-001"))

    print("\n=== SETELAH PENGEMBALIAN ===")
    perpus.tampilkan_semua()

    print("\n=== TEST __repr__ ===")
    print(repr(buku1))
