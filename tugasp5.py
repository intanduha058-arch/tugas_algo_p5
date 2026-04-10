nama = ["Asep", "Budi", "Cecep"]
nim = ["10121001", "10121002", "10121003"]
mk = ["MK1", "MK2", "MK3", "MK4"]

nilai = [
    [50, 70, 40, 80],   # Asep
    [78, 78, 80, 65],   # Budi
    [57, 88, 67, 69]    # Cecep
]

rata_mhs = []

for i in range(len(nilai)):
    total = sum(nilai[i])
    rata = total / len(nilai[i])
    rata_mhs.append(rata)

idx_terpintar = rata_mhs.index(max(rata_mhs))

print("Mahasiswa Terpintar :", nama[idx_terpintar], "(Nilai :", round(rata_mhs[idx_terpintar], 2), ")")

rata_mk = []

for j in range(len(mk)):
    total = 0
    for i in range(len(nilai)):
        total += nilai[i][j]
    rata = total / len(nilai)
    rata_mk.append(rata)

idx_terkecil = rata_mk.index(min(rata_mk))

print("Mata Kuliah Nilai Terkecil :", mk[idx_terkecil], "(Nilai :", round(rata_mk[idx_terkecil], 2), ")")