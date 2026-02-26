class Rekening:
    def __init__(self, nomor_rekening, pemilik, pin, saldo_awal=0, bank="Bank Unismuh"):
        # Public
        self.bank = bank

        # Protected
        self._nomor_rekening = nomor_rekening
        self._pemilik = pemilik

        # Private
        self.__saldo = saldo_awal
        self.__pin = pin
        self.__riwayat_transaksi = []

    # ===============================
    # PROPERTY
    # ===============================

    @property
    def saldo(self):
        return self.__saldo

    @property
    def pemilik(self):
        return self._pemilik

    @pemilik.setter
    def pemilik(self, nama_baru):
        if not nama_baru or len(nama_baru) < 3:
            raise ValueError("Nama minimal 3 karakter")
        self._pemilik = nama_baru

    # ===============================
    # METHOD PRIVATE
    # ===============================

    def __verifikasi_pin(self, pin):
        return pin == self.__pin

    def __catat_transaksi(self, jenis, jumlah):
        self.__riwayat_transaksi.append({
            "jenis": jenis,
            "jumlah": jumlah,
            "saldo_setelah": self.__saldo
        })

    # ===============================
    # METHOD UTAMA
    # ===============================

    def setor(self, jumlah, pin):
        if not self.__verifikasi_pin(pin):
            return "PIN salah!"
        if jumlah <= 0:
            return "Jumlah harus > 0"

        self.__saldo += jumlah
        self.__catat_transaksi("SETOR", jumlah)
        return "Setor berhasil"

    def tarik(self, jumlah, pin):
        if not self.__verifikasi_pin(pin):
            return "PIN salah!"
        if jumlah <= 0:
            return "Jumlah harus > 0"
        if jumlah > self.__saldo:
            return "Saldo tidak cukup"

        self.__saldo -= jumlah
        self.__catat_transaksi("TARIK", jumlah)
        return "Tarik berhasil"

    def transfer(self, tujuan, jumlah, pin):
        if not self.__verifikasi_pin(pin):
            return "PIN salah!"
        if jumlah <= 0:
            return "Jumlah harus > 0"
        if jumlah > self.__saldo:
            return "Saldo tidak cukup"

        self.__saldo -= jumlah
        tujuan.__saldo += jumlah

        self.__catat_transaksi("TRANSFER KELUAR", jumlah)
        tujuan.__catat_transaksi("TRANSFER MASUK", jumlah)

        return "Transfer berhasil"

    def cek_riwayat(self, pin):
        if not self.__verifikasi_pin(pin):
            return "PIN salah!"

        print("\n=== RIWAYAT TRANSAKSI ===")
        for t in self.__riwayat_transaksi:
            print(f"{t['jenis']:15} | Rp {t['jumlah']:10,.0f} | Saldo: Rp {t['saldo_setelah']:10,.0f}")

    def ganti_pin(self, pin_lama, pin_baru):
        if not self.__verifikasi_pin(pin_lama):
            return "PIN lama salah!"
        if len(pin_baru) != 6 or not pin_baru.isdigit():
            return "PIN baru harus 6 digit angka"

        self.__pin = pin_baru
        return "PIN berhasil diganti"

    def __str__(self):
        return f"[{self.bank}] {self._nomor_rekening} - {self._pemilik} (Saldo: Rp {self.__saldo:,.0f})"


# ===================================
# DEMONSTRASI
# ===================================

if __name__ == "__main__":

    rek1 = Rekening("001", "Fajar Eka Alamsyah", "123456", 5000000)
    rek2 = Rekening("002", "Siti Rahmah", "654321", 3000000)

    print(rek1)
    print(rek2)

    print("\n--- SETOR ---")
    print(rek1.setor(1000000, "123456"))

    print("\n--- TARIK ---")
    print(rek1.tarik(500000, "123456"))

    print("\n--- TRANSFER ---")
    print(rek1.transfer(rek2, 1000000, "123456"))
