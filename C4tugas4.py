import math


class BangunRuang:
    def __init__(self, nama):
        self.nama = nama

    def volume(self):
        raise NotImplementedError("Method volume() harus diimplementasikan subclass.")

    def luas_permukaan(self):
        raise NotImplementedError("Method luas_permukaan() harus diimplementasikan subclass.")

    def info(self):
        raise NotImplementedError("Method info() harus diimplementasikan subclass.")

    def __gt__(self, other):
        return self.volume() > other.volume()

    def __eq__(self, other):
        return abs(self.volume() - other.volume()) < 0.01

    def __lt__(self, other):
        return self.volume() < other.volume()

    def __str__(self):
        return f"{self.nama} (V={self.volume():.2f})"


# ===================== KUBUS =====================
class Kubus(BangunRuang):
    def __init__(self, sisi):
        super().__init__("Kubus")
        self.sisi = sisi

    def volume(self):
        return self.sisi ** 3

    def luas_permukaan(self):
        return 6 * self.sisi ** 2

    def info(self):
        return (
            f"{self.nama} [sisi={self.sisi}]\n"
            f"  Volume         : {self.volume():.2f}\n"
            f"  Luas Permukaan : {self.luas_permukaan():.2f}"
        )

    @classmethod
    def dari_volume(cls, vol):
        sisi = vol ** (1/3)
        return cls(sisi)

    @staticmethod
    def is_valid(sisi):
        return isinstance(sisi, (int, float)) and sisi > 0


# ===================== BALOK =====================
class Balok(BangunRuang):
    def __init__(self, panjang, lebar, tinggi):
        super().__init__("Balok")
        self.panjang = panjang
        self.lebar = lebar
        self.tinggi = tinggi

    def volume(self):
        return self.panjang * self.lebar * self.tinggi

    def luas_permukaan(self):
        p, l, t = self.panjang, self.lebar, self.tinggi
        return 2 * (p*l + p*t + l*t)

    def info(self):
        return (
            f"{self.nama} [p={self.panjang}, l={self.lebar}, t={self.tinggi}]\n"
            f"  Volume         : {self.volume():.2f}\n"
            f"  Luas Permukaan : {self.luas_permukaan():.2f}"
        )

    @classmethod
    def dari_kubus(cls, sisi):
        return cls(sisi, sisi, sisi)

    @staticmethod
    def is_valid(panjang, lebar, tinggi):
        return all(isinstance(x, (int, float)) and x > 0 for x in (panjang, lebar, tinggi))


# ===================== TABUNG =====================
class Tabung(BangunRuang):
    def __init__(self, jari_jari, tinggi):
        super().__init__("Tabung")
        self.jari_jari = jari_jari
        self.tinggi = tinggi

    def volume(self):
        return math.pi * self.jari_jari**2 * self.tinggi

    def luas_permukaan(self):
        r, t = self.jari_jari, self.tinggi
        return 2 * math.pi * r * (r + t)

    def info(self):
        return (
            f"{self.nama} [r={self.jari_jari}, t={self.tinggi}]\n"
            f"  Volume         : {self.volume():.2f}\n"
            f"  Luas Permukaan : {self.luas_permukaan():.2f}"
        )

    @classmethod
    def dari_volume(cls, vol, tinggi):
        r = math.sqrt(vol / (math.pi * tinggi))
        return cls(r, tinggi)

    @staticmethod
    def is_valid(jari_jari, tinggi):
        return all(isinstance(x, (int, float)) and x > 0 for x in (jari_jari, tinggi))


# ===================== BOLA =====================
class Bola(BangunRuang):
    def __init__(self, jari_jari):
        super().__init__("Bola")
        self.jari_jari = jari_jari

    def volume(self):
        return (4/3) * math.pi * self.jari_jari**3

    def luas_permukaan(self):
        return 4 * math.pi * self.jari_jari**2

    def info(self):
        return (
            f"{self.nama} [r={self.jari_jari}]\n"
            f"  Volume         : {self.volume():.2f}\n"
            f"  Luas Permukaan : {self.luas_permukaan():.2f}"
        )

    @classmethod
    def dari_volume(cls, vol):
        r = ((3 * vol) / (4 * math.pi)) ** (1/3)
        return cls(r)

    @staticmethod
    def is_valid(jari_jari):
        return isinstance(jari_jari, (int, float)) and jari_jari > 0


# ===================== DEMONSTRASI =====================
if __name__ == "__main__":

    kubus = Kubus(5)
    balok = Balok(8, 4, 3)
    tabung = Tabung(7, 10)
    bola = Bola(6)

    print("=== INFO BANGUN RUANG ===")
    bangun_list = [kubus, balok, tabung, bola]
    for bangun in bangun_list:
        print(bangun.info())
        print()

    print("=== ALTERNATIVE CONSTRUCTOR ===")
    kubus2 = Kubus.dari_volume(125)
    print(kubus2.info())

    print("\n=== VALIDASI ===")
    print("Kubus.is_valid(5)  :", Kubus.is_valid(5))
    print("Kubus.is_valid(-2) :", Kubus.is_valid(-2))

    print("\n=== OPERATOR OVERLOADING ===")
    print(kubus, ">", balok, "?", kubus > balok)
    print(kubus, "==", kubus2, "?", kubus == kubus2)

    print("\n=== URUTAN BERDASARKAN VOLUME ===")
    urut_volume = sorted(bangun_list, key=lambda b: b.volume())
    print("Kecil -> Besar:")
    for i, b in enumerate(urut_volume, 1):
        print(f"{i}. {b.nama:<8} -> Volume: {b.volume():.2f}")

    print("\nBesar -> Kecil:")
    urut_desc = sorted(bangun_list, key=lambda b: b.volume(), reverse=True)
    for i, b in enumerate(urut_desc, 1):
        print(f"{i}. {b.nama:<8} -> Volume: {b.volume():.2f}")

    print("\n=== TEST ABSTRACT ===")
    try:
        br = BangunRuang("Test")
        br.volume()
    except NotImplementedError as e:
        print("Error:", e)
