"""
==============================================================
TUGAS 3 - Kalkulator Serbaguna
Chapter 3 : Control Flow & Fungsi
Laboratorium Python & Dasar AI
Universitas Muhammadiyah Makassar
==============================================================
"""

# --- Fungsi Kalkulator ---
def kalkulator(a, b, operasi="+"):
    """
    Kalkulator dasar dengan default parameter.
    """
    try:
        if operasi == "+":
            return a + b
        elif operasi == "-":
            return a - b
        elif operasi == "*":
            return a * b
        elif operasi == "/":
            return a / b if b != 0 else "Error: Pembagian dengan nol"
        elif operasi == "//":
            return a // b if b != 0 else "Error: Pembagian dengan nol"
        elif operasi == "%":
            return a % b if b != 0 else "Error: Pembagian dengan nol"
        elif operasi == "**":
            return a ** b
        else:
            return None
    except Exception as e:
        return f"Error: {e}"


# --- Fungsi Statistik ---
def statistik(*args):
    """
    Menghitung statistik dari sekumpulan angka.
    """
    return {
        "min": min(args),
        "max": max(args),
        "sum": sum(args),
        "mean": sum(args) / len(args),
        "count": len(args)
    }


# --- Fungsi Format Output ---
def format_output(**kwargs):
    """
    Mencetak data dalam format key: value yang rapi.
    """
    for key, value in kwargs.items():
        print(f"{key:<15}: {value}")


# --- Demonstrasi ---
if __name__ == "__main__":

    # Kalkulator
    print("=== Kalkulator ===")
    print(f"10 + 3 = {kalkulator(10, 3, '+')}")
    print(f"10 / 0 = {kalkulator(10, 0, '/')}")

    # Statistik
    print("\n=== Statistik ===")
    hasil_stat = statistik(85, 90, 78, 92, 65, 88, 73)
    print(hasil_stat)

    # Format Output
    print("\n=== Format Output ===")
    format_output(nama="Muhammad Khadafi", nim="105841113021", jurusan="Informatika")

    # Lambda + map() -> kuadrat
    angka = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    kuadrat = list(map(lambda x: x ** 2, angka))
    print(f"\nKuadrat: {kuadrat}")

    # Lambda + filter() -> bilangan genap
    genap = list(filter(lambda x: x % 2 == 0, angka))
    print(f"Genap  : {genap}")

    # Lambda + sorted() -> urutkan list of tuple
    mahasiswa = [("Ahmad", 85), ("Siti", 92), ("Budi", 78), ("Dewi", 90)]
    by_nilai = sorted(mahasiswa, key=lambda x: x[1], reverse=True)
    print(f"\nUrut by nilai: {by_nilai}")
