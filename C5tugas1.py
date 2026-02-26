"""
==========================================================
 TUGAS 1 - Operasi NumPy
 Chapter 5: NumPy & Pandas
==========================================================
"""

import numpy as np


def buat_array(seed=42):
    np.random.seed(seed)
    return np.random.randint(10, 100, size=(5, 5))


def info_array(arr):
    print("Array:")
    print(arr)
    print("\nShape:", arr.shape)
    print("Ukuran:", arr.size)
    print("Tipe Data:", arr.dtype)


def statistik_array(arr):
    print("\nStatistik:")
    print("Nilai Minimum :", np.min(arr))
    print("Nilai Maximum :", np.max(arr))
    print("Rata-rata     :", np.mean(arr))
    print("Total Jumlah  :", np.sum(arr))
    print("Standar Dev   :", np.std(arr))


def operasi_array(arr):
    print("\nOperasi Matematika:")
    print("Array + 10:")
    print(arr + 10)

    print("\nArray * 2:")
    print(arr * 2)

    print("\nAkar Kuadrat:")
    print(np.sqrt(arr))


def slicing_array(arr):
    print("\nSlicing:")
    print("Baris pertama:", arr[0])
    print("Kolom pertama:", arr[:, 0])
    print("Sub-array 2x2 (pojok kiri atas):")
    print(arr[:2, :2])


def transpose_dan_reshape(arr):
    print("\nTranspose:")
    print(arr.T)

    print("\nReshape (1D):")
    print(arr.reshape(-1))


if __name__ == "__main__":

    print("=" * 50)
    print(" TUGAS 1 - NUMPY")
    print("=" * 50)

    array = buat_array()

    info_array(array)
    statistik_array(array)
    operasi_array(array)
    slicing_array(array)
    transpose_dan_reshape(array)
