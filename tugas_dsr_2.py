# Program Menghitung Gaji Karyawan PT. DINGIN DAMAI

# Gaji pokok
gaji_pokok = 300000

print("=== Program Hitung Gaji PT. DINGIN DAMAI ===")

# Input data karyawan
nama = input("Masukkan nama karyawan: ")

# Input golongan jabatan
print("\nGolongan Jabatan:")
print("1. 5%")
print("2. 10%")
print("3. 15%")
golongan = int(input("Masukkan golongan jabatan (1-3): "))

# Tentukan tunjangan jabatan
if golongan == 1:
    tj_jabatan = 0.05 * gaji_pokok
elif golongan == 2:
    tj_jabatan = 0.10 * gaji_pokok
elif golongan == 3:
    tj_jabatan = 0.15 * gaji_pokok
else:
    tj_jabatan = 0
    print("Golongan tidak valid, tunjangan jabatan = 0")

# Input tingkat pendidikan
    print("\nTingkat Pendidikan:")
    print("1. SMA (2.5%)")
    print("2. D1  (5%)")
    print("3. D3  (20%)")
    print("4. S1  (30%)")
pendidikan = int(input("Masukkan tingkat pendidikan (1-4): "))

# Tentukan tunjangan pendidikan
if pendidikan == 1:
    tj_pendidikan = 0.025 * gaji_pokok
elif pendidikan == 2:
    tj_pendidikan = 0.05 * gaji_pokok
elif pendidikan == 3:
    tj_pendidikan = 0.20 * gaji_pokok
elif pendidikan == 4:
    tj_pendidikan = 0.30 * gaji_pokok
else:
    tj_pendidikan = 0
    print("Tingkat pendidikan tidak valid, tunjangan pendidikan = 0")

# Input jam kerja
jam_kerja = int(input("\nMasukkan jumlah jam kerja dalam 1 hari: "))

# Hitung honor lembur
if jam_kerja > 8:
    lembur = (jam_kerja - 8) * 3500
else:
    lembur = 0

# Hitung total gaji
total_gaji = gaji_pokok + tj_jabatan + tj_pendidikan + lembur

# Tampilkan hasil
print("\n=== RINCIAN GAJI KARYAWAN ===")
print(f"Nama Karyawan       : {nama}")
print(f"Gaji Pokok          : Rp {gaji_pokok:,.0f}")
print(f"Tunjangan Jabatan   : Rp {tj_jabatan:,.0f}")
print(f"Tunjangan Pendidikan: Rp {tj_pendidikan:,.0f}")
print(f"Honor Lembur        : Rp {lembur:,.0f}")
print("---------------------------------------")
print(f"Total Gaji Diterima : Rp {total_gaji:,.0f}")
