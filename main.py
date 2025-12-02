while True:
    email = input("Masukkan email: ")
    print(f"Memeriksa email: {email.rfind('@')}")
    if email == "":
        print("Email tidak boleh kosong, coba lagi!")
    elif " " in email:
        print("Email tidak boleh mengandung spasi, coba lagi!")
    elif email.count("@") != 1:
        print("Email harus mengandung tepat satu '@', coba lagi!")
    elif email.startswith("@") or email.endswith("@"):
        print("Email tidak boleh diawali atau diakhiri dengan '@', coba lagi!")
    elif email.count(".") < 1:
        print("Email harus mengandung setidaknya satu '.', coba lagi!")
    elif email.startswith(".") or email.endswith("."):
        print("Email tidak boleh diawali atau diakhiri dengan '.', coba lagi!")
    elif ".." in email:
        print("Email tidak boleh mengandung dua '.' berturut-turut, coba lagi!")
    elif email.index("@") > email.rindex("."):
        print("Tanda '.' harus muncul setelah '@', coba lagi!")
    elif "@" in email and "." in email:
        print("Email valid")
        break
    else:
        print("Email tidak valid, coba lagi!")
