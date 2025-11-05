username_benar = "fatahhh"
pw_benar = "patahati"
max_percobaan = 3
percobaan = 0 

while (percobaan < max_percobaan):
    username = input("username: ")
    pw = input("password: ")

    if (username == username_benar and pw == pw_benar):
        print("login berhasil")
        break
    else:
        percobaan += 1
        sisa = max_percobaan - percobaan
        print(f"login gagal, kesempatan tersisa: {sisa}")

    if (percobaan == max_percobaan):
        print("gagal login 3 kali, silahkan hubungi CS.")
        break
