#Muhammad Fatah Nurhidayat
#NIM : 2502621

print("hello world, " * 5)

"""ini komentar panjang yang tidak ada artinya, tidak usah dibaca, lorem ipsum dolor sit amet, lorem ipsum dolor sit amet, lorem ipsum dolor sit amet, lorem ipsum dolor sit amet
"""
#contoh penamaan variabel
NamaVariabel = "Cihuy"
Nama_Variabel = "Cihuy"
namavariabel = "Cihuy"

#menyimpan banyak nilai ke dalam beberapa variabel
a, b, c, d, e, = "thinky", "wingky", "dipsy", "lala", "ujang"
print(a)
print(b)
print(c)
print(d)
print(e)

#menyimpan satu nilai ke dalam beberapa variabel
a = b = c = "ZA WARUDO"
print(a)
print(b)
print(c)

x = 2
y = 6
print(str(x + y) + "5" * 4)

a = 20
b = 10
print("nilai a adalah", a)
print("nilai a adalah {0} dan b adalah {1}".format(a,b))
print(f"nilai a adalah {a} dan b adalah {b}")

#fungsi input untuk user
nama = input("masukan nama anda: ")
print(f"selamat datang yang mulia baginda raja maha agung, {nama}") 

umur = int(input("masukan umur anda: "))
print(f"umur anda adalah: {umur}")
print(type(umur))

#fungsi len
a = "pengen mie ayam asli buitenzorg"
print(len(a))

#multiline string
b = '''contoh multiline'''
print(b)

#slicing strings 
a = "halo, selamat pagi"
print(a[:5]) #dari karakter pertama
print(a[10:]) #dari karakter terakhir 

#modifikasi strings
a = "Hello, Sekai"
print(a.upper()) #mengubah string menjadi huruf kapital
print(a.lower()) #mengubah string menjadi huruf kecil

#strip > menghapus spasi sebelum/setelah teks sesungguhnya (whitespace)
a = " Hello, World"
b = "Helo, World "
print(a.strip()) 
print(b.strip()) 

a = "Hello, World!" 
print(a.replace("H", "J")) #replace > mengganti suatu karakter dengan karakter lain dalam string
print(a.split(",")) #split > mengembalikan string mejadi list di antara karakter dalam string

