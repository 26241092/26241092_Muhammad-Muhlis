# Tugas praktik / pertemuan 8 (11)
# Percabangan dasar: if-else
# Studi kasus: Analisis dua digit terakhir NIM menggunakan python

nama = input("Masukkan Nama: ")
nim = input("Masukkan NIM: ")

dua_digit = nim[-2:]
angka = int(dua-digit)

print("======= ANALISIS NIM =======")
print("Nama            :", nama.title())
print("NIM             :", nim)
print("Dua digit akhir :", dua_digit)

# T0DO 1: if-else untuk genap / ganjil
if angka % 2 == 0:
    print("Jenis bilangan : Genap")
else:
    print("Jenis bilangan : Ganjil")

# T0DO 2: if-else untuk angka >= 50
if angka >= 50:
    print("Kategori angka : 50 atau lebih")
else:
    print("Kategori angka : Kurang dari 50")

print("===============================")