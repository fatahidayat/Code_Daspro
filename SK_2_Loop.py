# MUHAMMAD FATAH NURHIDAYAT
# 2502621
# 1A

jumlah_hewan = int(input("Masukkan jumlah hewan yang akan diinput: "))
daftar_hewan = []
print("Silakan masukkan nama hewan:")
for i in range(jumlah_hewan):
    nama = input(f"Masukkan hewan ke-{i+1}: ")
    daftar_hewan.append(nama)

print("Output:")
for i in range(jumlah_hewan):
    print(f"hewan ke-{i+1} adalah {daftar_hewan[i]}")