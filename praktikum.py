# 1. Variabel dan Tipe Data
print("=== 1. Variabel dan Tipe Data ===")
var_int = 10
var_float = 3.14
var_str = "Halo, Python!"
var_list = [1, 2, 3, 4, 5]

print("Tipe var_int:", type(var_int))
print("Tipe var_float:", type(var_float))
print("Tipe var_str:", type(var_str))
print("Tipe var_list:", type(var_list))

# 2. List dan Manipulasi
print("\n=== 2. List dan Manipulasi ===")
belanja = ["beras", "minyak", "telur"]
belanja.append("gula")
belanja.append("kopi")

print("Daftar belanja:")
for item in belanja:
    print("-", item)

# 3. Dictionary
print("\n=== 3. Dictionary ===")
harga_belanja = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

total = sum(harga_belanja.values())
print("Daftar harga belanja:", harga_belanja)
print("Total harga semua belanjaan:", total)

# 4. Fungsi
print("\n=== 4. Fungsi ===")
import math

def hitung_lingkaran(r):
    luas = math.pi * r ** 2
    keliling = 2 * math.pi * r
    return luas, keliling

jari2 = 7
luas, keliling = hitung_lingkaran(jari2)
print(f"Lingkaran jari-jari {jari2}: luas = {luas:.2f}, keliling = {keliling:.2f}")

# 5. Percabangan
print("\n=== 5. Percabangan ===")
usia = int(input("Masukkan usia Anda: "))

if 0 <= usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("Usia tidak valid")
