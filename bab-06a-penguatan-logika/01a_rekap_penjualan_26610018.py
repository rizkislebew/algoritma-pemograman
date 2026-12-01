print("PROGRAM REKAP PENJUALAN")

n = int(input("Jumlah Hari: "))

if n <= 0:
    print("Jumlah data harus lebih dari 0.")
else:
    total_penjualan = 0
    jumlah_tercapai = 0
    jumlah_belum = 0

    for i in range(1, n + 1):
        penjualan = int(input(f"Penjualan hari ke-{i}: "))
        total_penjualan += penjualan

        if penjualan >= 100000:
            print("Status: Target Tercapai")
            jumlah_tercapai += 1
        else:
            print("Status Belum Tercapai")
            jumlah_belum += 1

    print("\nRekap:")
    print(f"Total Penjualan :   {total_penjualan}")
    print(f"Hari Tercapai   :   {jumlah_tercapai}")
    print(f"Hari Belum      :   {jumlah_belum}")

print("Program Selesai.")