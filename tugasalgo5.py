def input_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input harus berupa angka!")

def input_matriks(nama, baris, kolom):
    print(f"\nInput Matriks {nama}:")
    matriks = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            nilai = input_angka(f"{nama}[{i}][{j}] = ")
            row.append(nilai)
        matriks.append(row)
    return matriks

def tampilkan(m):
    for row in m:
        print(row)

def tambah(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def kurang(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def kali(A, B):
    hasil = []
    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            total = 0
            for k in range(len(B)):
                total += A[i][k] * B[k][j]
            row.append(total)
        hasil.append(row)
    return hasil

while True:
    print("\n=== MENU OPERASI MATRIKS ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("0. Exit")

    pilihan = input("Masukkan pilihan: ")

    if not pilihan.isdigit():
        print("Input harus angka!")
        continue

    pilihan = int(pilihan)

    if pilihan == 0:
        print("Program selesai.")
        break

    if pilihan not in [1, 2, 3]:
        print("Pilihan tidak valid!")
        continue

    baris = input_angka("Masukkan jumlah baris: ")
    kolom = input_angka("Masukkan jumlah kolom: ")

    A = input_matriks("A", baris, kolom)
    B = input_matriks("B", baris, kolom)

    print("\nMatriks A:")
    tampilkan(A)

    print("\nMatriks B:")
    tampilkan(B)

    if pilihan == 1:
        hasil = tambah(A, B)
        print("\nHasil Penjumlahan:")
        tampilkan(hasil)

    elif pilihan == 2:
        hasil = kurang(A, B)
        print("\nHasil Pengurangan:")
        tampilkan(hasil)

    elif pilihan == 3:
        hasil = kali(A, B)
        print("\nHasil Perkalian:")
        tampilkan(hasil)
