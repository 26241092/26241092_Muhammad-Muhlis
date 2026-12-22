nama = input("Masukkan nama :").strip()
nim = input("Masukkan NIM :").strip()

print(f"======= MANIPULASI STRING =======")
#1. Tampilkan nama dalam huruf kapital semua
print(f"Nama Kapital :", nama.upper())
#2. Tampilkan nama dengan titel()
print(f"Nama Titel :", nama.title())
#3. Hitung panjang nama
print(f"Panjang Nama :", len(nama))
#4. Tampilkan huruf pertama dan terakhir nama
print(f"Huruf Awal :", nama(0))
print(f"Huruf Akhir :", nama(-1))
#5. Ambil 2 karakter awal dan akhir Nim
print(f"Awal NIM :", nim[:2])
print(f"Akhir NIM :", nim[-2:])
#6. Ulangi Nim sebanyak dua kali
print(f"NIM Diulang :", nim * 2)
print("===========================")
