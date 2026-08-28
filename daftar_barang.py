daftar_barang = []

print("=== PROGRAM PENCATAT BARANG ===")
jumlah = int(input("Berapa barang yang ingin kamu catat? "))

for i in range(jumlah):
    nama_barang = input(f"Masukkan nama barang ke-{i + 1}: ")
    daftar_barang.append(nama_barang)

print("\nHASIL CATATAN BARANG:")
for barang in daftar_barang:
    if len(barang) > 5:
        print(f"- {barang} (Barang dengan jumlah huruf lebih dari 5)")
    else:
        print(f"- {barang} (Barang dengan jumlah huruf 5 atau kurang)")

print(f"\nTotal: {len(daftar_barang)} Barang.")