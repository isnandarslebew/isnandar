"""
==============================================================
TUGAS 4 - Permainan Tebak Angka
Chapter 3 : Control Flow & Fungsi
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

import random


def generate_angka(batas_bawah=1, batas_atas=100):
    return random.randint(batas_bawah, batas_atas)


def main_tebak_angka():
    target = generate_angka()
    maks_percobaan = 10

    print("=== PERMAINAN TEBAK ANGKA ===")
    print("Saya sudah memilih angka 1–100")
    print(f"Kamu punya {maks_percobaan} percobaan\n")

    percobaan = 1
    while percobaan <= maks_percobaan:
        try:
            tebakan = input(f"[Percobaan {percobaan}] Masukkan tebakan >> ")

            if tebakan.strip() == "":
                print("Input tidak boleh kosong!\n")
                continue

            tebakan = int(tebakan)

            if tebakan == target:
                print(f"\n✅ BENAR! Angkanya adalah {target}")
                print(f"🎉 Berhasil dalam {percobaan} percobaan")
                return
            elif tebakan > target:
                print("❌ Terlalu besar!\n")
            else:
                print("❌ Terlalu kecil!\n")

            percobaan += 1

        except ValueError:
            print("⚠️ Harus memasukkan ANGKA!\n")

    print(f"💀 GAME OVER! Angka yang benar adalah {target}")


if __name__ == "__main__":
    main_tebak_angka()
