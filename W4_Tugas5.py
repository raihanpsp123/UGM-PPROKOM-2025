nama = input("Masukkan nama siswa : ")
nilai = int(input(f"Masukkan nilai ujian {nama} : "))
if (nilai >= 70):
    print(f"Selamat kepada {nama}, Anda dinyatakan lulus")
else:
    print("Anda tidak lulus")