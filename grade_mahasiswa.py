nama = input("Masukkan nama mahasiswa: ")
nilai = int(input("Masukkan nilainya: "))

if nilai >= 90:
    print(f"Grade {nama} adalah A")
elif nilai >= 80:
    print(f"Grade {nama} adalah B")
elif nilai >= 70:
    print(f"Grade {nama} adalah C")
elif nilai >= 60:
    print(f"Grade {nama} adalah D-")
else:
    print(f"Grade {nama} adalah E")