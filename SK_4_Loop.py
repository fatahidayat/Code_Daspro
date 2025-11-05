# Muhammad Fatah Nurhidayat
# 2502621
# 1A

kelipatan = []
for angka in range(1, 81):
    if angka % 3 == 0 or angka % 5 == 0:
        kelipatan.append(str(angka))

print(", ".join(kelipatan))