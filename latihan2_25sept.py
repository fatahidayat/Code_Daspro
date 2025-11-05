#Muhammad Fatah Nurhidayat
#NIM : 2502621

students= {
    "Alice": "Computer Science",
    "Bob": "Mathematics",
    "Charlie": "Physics",
    "David": "Computer Science",
    "Eva": "Mathematics"
}

count_prodi= {}

for prodi in students.values():
    if prodi in count_prodi:
        count_prodi[prodi] += 1
    else:
        count_prodi[prodi] = 1

for prodi, jumlah in count_prodi.items():
    print(f"Prodi {prodi} sebanyak {jumlah}")
