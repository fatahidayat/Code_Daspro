# MUHAMMAD FATAH NURHIDAYAT
# NIM : 2502621 
# KELAS : 1A
# SKOR QUIZZIZ : BENAR 14 SALAH 1

buah = ["apel", "jeruk", "ceri", "durian", "apel", "mangga"]

# GANTI ITEM "CERI"
buah[2] = "cherry"
print(buah)

# TAMBAH ITEM DENGAN NAMA DAN INDEX YG DITENTUKAN USER
nama_buah = input("Masukkan nama buah: ")
index_buah = int(input("Masukkan index: "))

buah.insert(index_buah, nama_buah)
print(buah)

# URUTKAN ITEM LIST SESUAI ABJAD 
buah.sort()
print(buah)