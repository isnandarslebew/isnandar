"""
==============================================================
TUGAS 3 - Operator & Ekspresi
Chapter 1 : Dasar Python
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Variabel ---
# TODO: Deklarasikan dua variabel bilangan bulat
a = 10
b = 3


# --- Operator Aritmatika ---
# TODO: Tampilkan hasil semua operator aritmatika
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** {b} = {a ** b}")


# --- Operator Perbandingan ---
# TODO: Buat variabel boolean dari perbandingan a dan b
is_equal = a == b
is_greater = a > b
is_less = a < b

print(f"{a} == {b} : {is_equal}")
print(f"{a} > {b}  : {is_greater}")
print(f"{a} < {b}  : {is_less}")


# --- Operator Logika ---
# TODO: Demonstrasikan and, or, not dengan minimal 3 ekspresi
print(f"(a > 0) and (b > 0) = {(a > 0) and (b > 0)}")
print(f"(a > 0) or (b < 0)  = {(a > 0) or (b < 0)}")
print(f"not (a == b)        = {not (a == b)}")


# --- Operator Keanggotaan (in, not in) ---
# TODO: Buat sebuah list dan demonstrasikan operator in / not in
buah = ["apel", "mangga", "jeruk"]

print(f"'apel' in buah     = {'apel' in buah}")
print(f"'pisang' not in buah = {'pisang' not in buah}")


# --- Perbedaan == dan is ---
# TODO: Tunjukkan perbedaan == (equality) dan is (identity)
list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a

print(f"list_a == list_b : {list_a == list_b}")   # True (nilai sama)
print(f"list_a is list_b : {list_a is list_b}")   # False (objek berbeda)
print(f"list_a is list_c : {list_a is list_c}")   # True (objek sama)
