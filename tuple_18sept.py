# melihat jumlah item dalam tuple menggunakan len()
a = ("apel", "jeruk", "ceri", "durian", "apel")
print(len(a))

# melihat item tertentu
print(a[3])  

# mengambil item range tertentu
print(a[1:4]) 

# mengubah suatu item pada tuple, ubah ke dalam list terlebih dahulu
x = list(a)
x[3] = "melon"
a = tuple(x)
print(a)

# manipulasi data untuk menambah item tuple di index tertentu
x = list(a)
x.insert(1, "melon")
a = tuple(x)
print(a)

# menghapus data item
x = list(a) 
x.pop(2)
a = tuple(x)
print(a)

