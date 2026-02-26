"""
TUGAS 4 - Class Bangun Ruang
Nama : Fajar Eka Alamsyah
NIM  : 105841100322
"""

import math


# =========================================
# CLASS ABSTRACT
# =========================================
class BangunRuang:
    def __init__(self, nama):
        self.nama = nama

    def volume(self):
        raise NotImplementedError("Method volume() harus diimplementasikan subclass.")

    def luas_permuakaan(self):
        raise NotImplementedError("Method luas_permuakaan() harus diimplementasikan subclass.")

    def info(self):
        raise NotImplementedError("Method info() harus diimplementasikan subclass.")

    # Operator Overloading
    def __gt__(self, other):
        return self.volume() > other.volume()

    def __lt__(self, other):
        return self.volume() < other.volume()

    def __eq__(self, other):
        return abs(self.volume() - other.volume()) < 0.01

    def __str__(self):
        return f"{self.nama} (V={self.volume():.2f})"


# =========================================
# KUBUS
# =========================================
class Kubus(BangunRuang):
    def __init__(self, sisi):
        super().__init__("Kubus")
        self.sisi = sisi

    def volume(self):
        return self.sisi ** 3

    def luas_permuakaan(self):
        return 6 * (self.sisi ** 2)

    def info(self):
        return (
            f"Kubus [sisi={self.sisi}]\n"
            f"  Volume         : {self.volume():.2f}\n"
            f"  Luas Permukaan : {self.luas_permuakaan():.2f}"
        )

    @classmethod
    def dari_volume(cls, vol):
        sisi = vol ** (1/3)
        return cls(sisi)

    @staticmethod
    def is_valid(sisi):
        return sisi > 0


# =========================================
# BALOK
# =========================================
class Balok(BangunRuang):
    def __init__(self, p, l, t):
        super().__init__("Balok")
        self.p = p
        self.l = l
        self.t = t

    def volume(self):
        return self.p * self.l * self.t

    def luas_permuakaan(self):
        return 2 * (self.p*self.l + self.p*self.t + self.l*self.t)

    def info(self):
        return (
            f"Balok [p={self.p}, l={self.l}, t={self.t}]\n"
            f"  Volume         : {self.volume():.2f}\n"
            f"  Luas Permukaan : {self.luas_permuakaan():.2f}"
        )


# =========================================
# TABUNG
# =========================================
class Tabung(BangunRuang):
    def __init__(self, r, t):
        super().__init__("Tabung")
        self.r = r
        self.t = t

    def volume(self):
        return math.pi * self.r**2 * self.t

    def luas_permuakaan(self):
        return 2 * math.pi * self.r * (self.r + self.t)

    def info(self):
        return (
            f"Tabung [r={self.r}, t={self.t}]\n"
            f"  Volume         : {self.volume():.2f}\n"
            f"  Luas Permukaan : {self.luas_permuakaan():.2f}"
        )


# =========================================
# BOLA
# =========================================
class Bola(BangunRuang):
    def __init__(self, r):
        super().__init__("Bola")
        self.r = r

    def volume(self):
        return 4/3 * math.pi * self.r**3

    def luas_permuakaan(self):
        return 4 * math.pi * self.r**2

    def info(self):
        return (
            f"Bola [r={self.r}]\n"
            f"  Volume         : {self.volume():.2f}\n"
            f"  Luas Permukaan : {self.luas_permuakaan():.2f}"
        )


# =========================================
# DEMONSTRASI
# =========================================
if __name__ == "__main__":

    kubus = Kubus(5)
    balok = Balok(4, 3, 2)
    tabung = Tabung(3, 7)
    bola = Bola(6)

    print("=== INFO MASING-MASING BANGUN ===")
    print(kubus.info())
    print(balok.info())
    print(tabung.info())
    print(bola.info())

    # ===================================
    # SORTED + LAMBDA
    # ===================================
    print("\n=== URUTAN BERDASARKAN VOLUME ===")

    bangun_list = [kubus, balok, tabung, bola]

    urut_volume = sorted(bangun_list, key=lambda b: b.volume())

    print("Kecil -> Besar:")
    for i, b in enumerate(urut_volume, 1):
        print(f"  {i}. {b.nama:<8} -> Volume: {b.volume():>10.2f}")

    print("\nBesar -> Kecil:")
    urut_desc = sorted(bangun_list, key=lambda b: b.volume(), reverse=True)
    for i, b in enumerate(urut_desc, 1):
        print(f"  {i}. {b.nama:<8} -> Volume: {b.volume():>10.2f}")

    # ===================================
    # TEST ABSTRACT ERROR
    # ===================================
    print("\n=== TEST ABSTRACT (NotImplementedError) ===")
    try:
        br = BangunRuang("Test")
        br.volume()
    except NotImplementedError as e:
        print(f"Error: {e}")
