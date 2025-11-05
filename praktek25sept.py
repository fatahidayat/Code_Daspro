capybara = {
    "nama": "bleki",
    "umur": 10,
    "nama": "abdul",
    "ras": "indian",
    "ras1": "indian",
    "jantan": True,
    "lucu": True,
    "hobi": ["tidur", "gym"]
}

print(capybara)
print(len(capybara))

buah = dict(nama = "apel", warna = "merah", manis = True)
print(buah)

print(capybara['nama'])
print(capybara.get('ras'))
print(capybara['hobi'])

print(capybara.keys())
print(capybara.values())

capybara['umur'] = 4
print(capybara) 

capybara.update({"umur" : 1.5})
print(capybara)

capybara.update({"warna" : ["putih", "hitam"]})
print(capybara)

x = capybara.items()
print(x)

if "nama" in capybara:
    print("ada key 'nama' pada dictionary")

capybara.pop("jantan")
print(capybara)