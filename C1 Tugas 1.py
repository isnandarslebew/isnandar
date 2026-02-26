"""
==============================================================
TUGAS 1 - Biodata Mahasiswa
Chapter 1 : Dasar Python
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Deklarasi Variabel ---
# TODO: Deklarasikan variabel berikut dengan data Anda sendiri

nama_lengkap = "Fajar Eka Alamsyah"     # str: nama lengkap mahasiswa
nim = "105841100322"                  # str: Nomor Induk Mahasiswa
jurusan = "Informatika"               # str: nama jurusan
semester = 4                          # int: semester saat ini
ipk = 3.75                            # float: Indeks Prestasi Kumulatif
status_aktif = True                  # bool: apakah masih aktif kuliah


# --- Tampilkan Biodata ---
# TODO: Tampilkan semua data menggunakan f-string

print("===== BIODATA MAHASISWA =====")
print(f"Nama     : {nama_lengkap}")
print(f"NIM      : {nim}")
print(f"Jurusan  : {jurusan}")
print(f"Semester : {semester}")
print(f"IPK      : {ipk}")
print(f"Aktif    : {status_aktif}")
print("=============================")


# --- Tampilkan Tipe Data ---
# TODO: Tampilkan tipe data dari setiap variabel menggunakan type()

print(f"Tipe 'nama_lengkap' : {type(nama_lengkap)}")
print(f"Tipe 'nim'          : {type(nim)}")
print(f"Tipe 'jurusan'      : {type(jurusan)}")
print(f"Tipe 'semester'     : {type(semester)}")
print(f"Tipe 'ipk'          : {type(ipk)}")
print(f"Tipe 'status_aktif' : {type(status_aktif)}")


# --- Pemeriksaan Tipe Data ---
# TODO: Gunakan isinstance() untuk memeriksa tipe data

print("Cek tipe data:")
print(f"NIM bertipe str      : {isinstance(nim, str)}")
print(f"Semester bertipe int : {isinstance(semester, int)}")
