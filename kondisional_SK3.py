# MUHAMMAD FATAH NURHIDAYAT
# 2502621
# 1A

nama = input("Masukkan nama: ")
tugas = float(input("Masukkan nilai tugas: "))
UTS = float(input("Masukkan nilai UTS: "))
UAS = float(input("Masukkan nilai UAS: "))

rata_rata = (tugas + UTS + UAS) / 3
if(rata_rata >= 70):
    if (tugas >= 60 and UTS >= 60 and UAS >= 60):
        print(nama, "kamu LULUS tanpa remedial")
    else:
        print(nama, "kamu LULUS dengan remedial")
elif(rata_rata <= 70):
    if (rata_rata >= 50):
        print(nama, "kamu TIDAK LULUS, boleh remedial")
    else:
        print(nama, "kamu TIDAK LULUS dan tidak boleh remedial")