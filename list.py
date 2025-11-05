#Tipe data list

a = ["apel", "semangka", "kedondong", "alpukat", "apel"]

#melihat jumlah item
print(len(a))  

#mengambil item tertentu
print(a[2])     

#ambil item list range tertentu
print(a[1:4])  

#menambah item
a.append("sirsak")
print(a)

#mengganti item
a[2] = "manggis"
print(a)

#menghapus item
a.pop(3)
print(a)

#menambah item di list dari list lainnya
b = ["strawberry", "blueberry"]

print(a)
a.extend(b)
print(a)

#urutkan item sesuai abjadnya
print(a)
a.sort()
print(a)