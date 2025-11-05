# MUHAMMAD FATAH NURHIDAYAT
# NIM : 2502621 
# KELAS : 1A
# SKOR QUIZZIZ : BENAR 14 SALAH 1

lokasi = (
    ("Jakarta", (-6.2088, 106.8456)),
    ("Bandung", (-6.9175, 107.6191)),
    ("Surabaya", (-7.2575, 112.7521))
)

#tampilkan data koordinat untuk kota bandung
for kota, koordinat in lokasi:
    if kota == "Bandung":
        print("Koordinat Bandung:", koordinat)

# tampilkan jumlah lokasi yang tersimpan
print("Jumlah lokasi tersimpan:", len(lokasi))



