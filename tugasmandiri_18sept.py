# MUHAMMAD FATAH NURHIDAYAT
# NIM : 2502621 
# KELAS : 1A
# SKOR QUIZZIZ : BENAR 14 SALAH 1

nilai = (88,75,63,97,82,74,91,80,81,63)

#tampilkan data nilai maximum, minimum, dan nilai rata rata dari daftar nilai tersebut

nilai_max = max(nilai)
nilai_min = min(nilai)
rata_rata = sum(nilai) / len(nilai)

print("nilai maksimum:", nilai_max)
print("nilai minimum:", nilai_min)
print("nilai rata-rata:", rata_rata)

#tampilkan angka terbesar kedua dalam nilai tersebut

nilai_urut = sorted(set(nilai), reverse=True)  
print("nilai terbesar kedua:", nilai_urut[1])
