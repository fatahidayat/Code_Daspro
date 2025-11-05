# MUHAMMAD FATAH NURHIDAYAT
# 2502621
# 1A

jenis_kelamin = input("Jenis kelamin (pria/wanita): ").lower()
umur = int(input("Masukkan umur: "))
tinggi_badan = int(input("Tinggi badan: "))
IQ = int(input("IQ: "))

if jenis_kelamin == "wanita":
    if tinggi_badan >= 170 and umur >= 18 and umur <= 25 and IQ >= 130:
        print("kriteria ini memenuhi syarat untuk menjadi model catwalk")
    else:
        print("maaf, kriteria ini belum memenuhi syarat sebagai model catwalk")
elif jenis_kelamin == "pria":
    if tinggi_badan >= 175 and umur >= 1 and umur <= 25 and IQ >= 130:
        print("kriteria ini memenuhi syarat untuk menjadi model catwalk")
    else:
        print("maaf, kriteria ini belum memenuhi syarat untuk menjadi model catwalk")
else:
    print("Jenis kelamin tidak dikenali, harap masukkan 'pria' atau 'wanita'.")
