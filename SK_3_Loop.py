# Muhammad Fatah Nurhidayat
# 2502621
# 1A


n = int(input("Masukkan jumlah bilangan: "))
bilangan_list = []

print("Input:")
for i in range(n):
    bilangan = int(input(f"Bilangan ke - {i+1} : "))
    bilangan_list.append(bilangan)

print("Output:")
for bilangan in bilangan_list:
    if bilangan % 2 == 0:
        print(f"Bilangan {bilangan} adalah genap")
    else:
        print(f"Bilangan {bilangan} adalah ganjil")