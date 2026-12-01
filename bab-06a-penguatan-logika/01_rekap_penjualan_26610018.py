print("Rekap Penjualan")

jumlah_hari = int(input("Jumlah Hari: "))

if jumlah_hari <= 0:
    print("Jumlah hari harus lebih dari 0.")
else:
    total_penjualan = 0
    hari_tercapai = 0
    hari_belum = 0

    for hari in range(1, jumlah_hari + 1):
        penjualan = int(input(f"Penjualan hari ke:-{hari} "))
        total_penjualan += penjualan

        if penjualan >= 100000:
            print("Target Tercapai")
            hari_tercapai += 1
        else:
            print("Belum Tercapai")
            hari_belum += 1

    rata_rata = total_penjualan / jumlah_hari

    print("\nRekap:")
    print(f"Total Penjualan :   {total_penjualan}")
    print(f"Rata-rata       :   {rata_rata}")
    print(f"Hari Tercapai   :   {hari_tercapai}")
    print(f"Hari Belum      :   {hari_belum}")

print("Program Selesai.")