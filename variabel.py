#Soal 1 KAlkulator Omset harian

harga_kopi = 18000
jumlah_kopi = 45

harga_teh = 12000
jumlah_teh = 30

harga_roti = 15000
jumlah_roti = 20

# Tugas : hitung omset tiap menu + total omset
# Hint : omset = harga * jumlah
# Terus print pake f-string biar rapi : f"omset Kopi : Rp{omset_kopi}"
print("Kalkulator omset harian")
# Jawab:
omset_kopi = harga_kopi * jumlah_kopi
print("omset_kopi= Rp " , omset_kopi)

omset_teh = harga_teh * jumlah_teh
print("omset_teh= Rp " , omset_teh)

omset_roti = harga_roti * jumlah_roti
print("omset_roti= Rp " , omset_roti)

#sehingga:
total_omset = omset_kopi + omset_teh + omset_roti
print("total omset = Rp ", total_omset)

# Soal 2 Deteksi Tipe Data
print("Deteksi Type Data")
data1 = "25"
data2 = 25
data3 = 25.0
data4 = int(data1)
#Tugas: pake fungsi type() buat cek type data masing-masing
#print(type(data1)), print(type(data2)), print(type(data3))
#terus coba jumlahin data1 + data2. Error kan? Benerin pake int() biar bisa dijumlahin

#Jawab:
print(("type_data1 = "), data1, type(data1))
print(("type_data2 = "), data2, type(data2))
print(("type_data3 = "), data3, type(data3))

Jumlah_data = data4 + data2 + data3
print(("Jumlah_data = "), Jumlah_data)

# Soal 3 : Ngitung Diskon - Latihan Boolean + Math
print("Member dapet Diskon 10% kalau belanja >100ribu")
#data input
total_belanja = 90000
status_member = True  #True = member
diskon = 0
belanja_banyak = total_belanja > 100000
print(belanja_banyak)
#Tugas:
#1. Bikin variabel diskon = 0
#2. Kalau member dan belanja > 100000, diskon = 10% dari total_belanja
#3. Hitung total_bayar = total belanja - diskon
#4. Print semua: total belanja, diskon, total bayar
#Hint: 10% = 0,1 , dan pake if

if status_member == True and total_belanja > 100000:
    diskon = total_belanja * 0.1 #0.1 = 10%
total_bayar = total_belanja - diskon
print(f"status_member: {status_member}")
print(f"Total Belanja: Rp{total_belanja}")
print(f"Diskon: Rp{diskon}")
print(f"Total Bayar: Rp{total_bayar}")
