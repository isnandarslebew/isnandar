# ==================================================
# TUGAS 2 - Kalkulator Konversi Suhu
# Chapter 1 : Dasar Python
# ==================================================

def konversi_suhu(celsius):
    """
    Konversi suhu dari Celsius ke Fahrenheit, Reamur, dan Kelvin.

    Args:
        celsius (float): Suhu dalam Celsius.

    Returns:
        tuple: (fahrenheit, reamur, kelvin)
    """
    fahrenheit = (celsius * 9/5) + 32
    reamur = celsius * 4/5
    kelvin = celsius + 273.15
    return fahrenheit, reamur, kelvin


# ==================================================
# Pengujian fungsi dengan minimal 3 nilai Celsius berbeda
# ==================================================

nilai_celsius = [0, 100, 37.5]

for c in nilai_celsius:
    f, r, k = konversi_suhu(c)
    print(f"{c:.2f}°C = {f:.2f}°F = {r:.2f}°R = {k:.2f}K")
