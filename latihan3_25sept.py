# Muhammad Fatah Nurhidayat
# NIM : 2502621

student_info = {
    "Alice": {"age": 20, "major": "Computer Science"},
    "Bob": {"age": 21, "major": "Mathematics"},
    "Charlie": {"age": 19, "major": "Physics"},
}

nama = input("Input nama siswa : ")
nama = nama.capitalize()

umur = student_info[nama]["age"]
prodi = student_info[nama]["major"]

print(f"Umur {nama} adalah {umur} dan prodinya adalah {prodi}")
