# Studi Kasus Searching
# MUHAMMAD FATAH NURHIDAYAT
# 2502621
# 1A

# NO 1

def linearsearch(stok, item):
    item_norm = item.strip().lower()
    for i, name in enumerate(stok):
        if name.lower() == item_norm:
            return i
    return -1

stok = [
    "Pensil", "Pulpen", "Buku Tulis", "Penghapus", "Spidol",
    "Penggaris", "Rautan", "Stapler", "Kertas A4", "Map",
    "Notes", "Baterai", "Charger", "Tape", "Lem"
]
user_input = input("Masukkan nama barang yang dicari: ")
result = linearsearch(stok, user_input)
if result != -1:
    print(f"Barang '{stok[result]}' ditemukan pada indeks {result}.")
else:
    print(f"Barang '{user_input}' tidak ditemukan dalam stok.")
   
# NO 2 

def nama_mahasiswa(daftar_nama, cari_nama):
    cari_norm = cari_nama.strip().lower()
    for i, name in enumerate(daftar_nama):
        if name.lower() == cari_norm:
            return i
    return -1

daftar_nama = [
    "Dzakwan", "Jilan", "Arfa", "Vito", "Indra",
    "Rizki", "Rizky", "Irwan", "Rian", "Anton",
    "Ronaldo", "Messi", "Salah", "Ipul", "Jerry",
    "Tom", "Holland", "Daryl", "Dixon", "Ujangkedu"
]
user_input = input("Masukkan nama mahasiswa yang dicari: ")
result = nama_mahasiswa(daftar_nama, user_input)
if result != -1:
    print(f"Mahasiswa '{daftar_nama[result]}' ditemukan pada indeks {result}.")
else:
    print(f"Mahasiswa '{user_input}' tidak ditemukan dalam daftar.")

# NO 3 

import time

def linearsearch(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binarysearch(arr, target):
    indexLow, indexHigh = 0, len(arr) - 1

    while indexLow <= indexHigh:
        middle = (indexLow + indexHigh) // 2
        middleValue = arr[middle]

        if middleValue == target:
            return middle
        elif middleValue < target:
            indexLow = middle + 1
        else:
            indexHigh = middle - 1
    return -1

data_array =  [1, 2, 5, 7, 8, 10, 16, 18, 19, 23, 24, 26, 28, 29, 32, 33, 34, 35, 36, 38, 40, 41, 42, 43, 44, 46, 48, 49, 51, 55, 57, 58, 59, 60, 63, 65, 66, 69, 74, 75, 76, 77, 78, 79, 81, 82, 85, 90, 93,100]
target_nilai = 60
start_time = time.time()
linear_result = linearsearch(data_array, target_nilai)
linear_time = time.time() - start_time
start_time = time.time()
binary_result = binarysearch(data_array, target_nilai)
binary_time = time.time() - start_time
if linear_result != -1:
    print(f"Linear Search: Nilai {target_nilai} ditemukan pada indeks {linear_result}. Waktu eksekusi: {linear_time:.10f} detik.")
else:
    print(f"Linear Search: Nilai {target_nilai} tidak ditemukan. Waktu eksekusi: {linear_time:.10f} detik.")
if binary_result != -1:
    print(f"Binary Search: Nilai {target_nilai} ditemukan pada indeks {binary_result}. Waktu eksekusi: {binary_time:.10f} detik.")
else:
    print(f"Binary Search: Nilai {target_nilai} tidak ditemukan. Waktu eksekusi: {binary_time:.10f} detik.")
