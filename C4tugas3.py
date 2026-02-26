"""
==============================================================
TUGAS 2 - Sistem Akademik dengan Inheritance
Chapter 4 : Object-Oriented Programming
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""


# =========================
# Class Parent
# =========================
class Orang:
    """Class dasar untuk merepresentasikan seseorang."""

    def __init__(self, nama, umur, alamat):
        self.nama = nama
        self.umur = umur
        self.alamat = alamat

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur}, Alamat: {self.alamat}"

    def __str__(self):
        return self.nama


# =========================
# Class Mahasiswa
# =========================
class Mahasiswa(Orang):
    """Representasi mahasiswa, turunan dari Orang."""

    def __init__(self, nama, umur, alamat, nim, jurusan, semester):
        super().__init__(nama, umur, alamat)
        self.nim = nim
        self.jurusan = jurusan
        self.semester = semester
        self.daftar_mk = []

    def tambah_mk(self, nama_mk, sks, nilai):
        self.daftar_mk.append({
            "nama": nama_mk,
            "sks": sks,
            "nilai": nilai
        })

    def hitung_ipk(self):
        if not self.daftar_mk:
            return 0.0

        bobot = {"A": 4, "B": 3, "C": 2, "D": 1, "E": 0}
        total_bobot = sum(bobot[mk["nilai"]] * mk["sks"] for mk in self.daftar_mk)
        total_sks = sum(mk["sks"] for mk in self.daftar_mk)
        return round(total_bobot / total_sks, 2)

    def info(self):
        return (
            f"{super().info()}\n"
            f"NIM: {self.nim}\n"
            f"Jurusan: {self.jurusan}\n"
            f"Semester: {self.semester}\n"
            f"IPK: {self.hitung_ipk()}"
        )


# =========================
# Class Dosen
# =========================
class Dosen(Orang):
    """Representasi dosen, turunan dari Orang."""

    def __init__(self, nama, umur, alamat, nidn, bidang_keahlian):
        super().__init__(nama, umur, alamat)
        self.nidn = nidn
        self.bidang_keahlian = bidang_keahlian
        self.daftar_mk_diampu = []

    def tambah_mk_diampu(self, nama_mk):
        self.daftar_mk_diampu.append(nama_mk)

    def info(self):
        mk = ", ".join(self.daftar_mk_diampu) if self.daftar_mk_diampu else "-"
        return (
            f"{super().info()}\n"
            f"NIDN: {self.nidn}\n"
            f"Bidang Keahlian: {self.bidang_keahlian}\n"
            f"Mata Kuliah Diampu: {mk}"
        )


# =========================
# Class Asisten (Multilevel)
# =========================
class Asisten(Mahasiswa):
    """Representasi asisten laboratorium (Mahasiswa -> Orang)."""

    def __init__(self, nama, umur, alamat, nim, jurusan, semester, lab, dosen_pembimbing):
        super().__init__(nama, umur, alamat, nim, jurusan, semester)
        self.lab = lab
        self.dosen_pembimbing = dosen_pembimbing

    def info(self):
        return (
            f"{super().info()}\n"
            f"Lab: {self.lab}\n"
            f"Dosen Pembimbing: {self.dosen_pembimbing}"
        )


# =========================
# Demonstrasi
# =========================
if __name__ == "__main__":

    print("=== DEMONSTRASI SISTEM AKADEMIK ===\n")

    mhs = Mahasiswa(
        "Fajar Eka Alamsyah", 20, "Makassar",
        "105841113021", "Informatika", 4
    )

    mhs.tambah_mk("Algoritma", 3, "A")
    mhs.tambah_mk("Struktur Data", 3, "B")
    mhs.tambah_mk("Basis Data", 3, "A")

    dosen = Dosen(
        "Dr. Andi", 45, "Makassar",
        "1987654321", "Artificial Intelligence"
    )
    dosen.tambah_mk_diampu("Machine Learning")
    dosen.tambah_mk_diampu("Deep Learning")

    asisten = Asisten(
        "Rizky", 21, "Makassar",
        "105841113099", "Informatika", 6,
        "Lab AI", "Dr. Andi"
    )
    asisten.tambah_mk("Machine Learning", 3, "A")

    print("--- Mahasiswa ---")
    print(mhs.info(), "\n")

    print("--- Dosen ---")
    print(dosen.info(), "\n")

    print("--- Asisten ---")
    print(asisten.info(), "\n")

    print("=== PENGECEKAN TIPE ===")
    print("isinstance(asisten, Mahasiswa):", isinstance(asisten, Mahasiswa))
    print("isinstance(asisten, Orang):", isinstance(asisten, Orang))
    print("issubclass(Asisten, Mahasiswa):", issubclass(Asisten, Mahasiswa))
    print("issubclass(Mahasiswa, Orang):", issubclass(Mahasiswa, Orang))
