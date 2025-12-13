def tampilkan_header():
    print("=" * 43)
    print("     SELAMAT DATANG DI TOKO SERBAGUNA     ")
    print("=" * 43)

def hitung_subtotal(daftar_harga, daftar_jumlah):
    total = 0
    for i in range(len(daftar_harga)):
        total += daftar_harga[i] * daftar_jumlah[i]
    return total


def hitung_diskon(subtotal):
    if subtotal >= 500000:
        persen = 10
    elif subtotal >= 300000:
        persen = 5
    else:
        persen = 0
    jumlah_diskon = subtotal * persen / 100
    return jumlah_diskon, persen

def tampilkan_struk(semua_nama, semua_harga, semua_jumlah, subtotal, total_diskon, persen_diskon):
    print("=" * 43)
    print("         STRUK PEMBELIAN ANDA            ")
    print("=" * 43)
    print("Detail Belanja:")
    for i in range(len(semua_nama)):
        nama = semua_nama[i]
        harga = semua_harga[i]
        jumlah = semua_jumlah[i]
        total = harga * jumlah
        print(f"{i+1}. {nama:<18} ({jumlah} x Rp {harga}) = Rp {total}")
    print("-" * 43)
    print(f"Subtotal            : Rp {subtotal}")
    print(f"Diskon ({persen_diskon}%)        : - Rp {total_diskon}")
    print("-" * 43)
    print(f"Total yang harus dibayar: Rp {subtotal - total_diskon}")
    print("=" * 43)
    print("      TERIMA KASIH TELAH BERBELANJA!     ")
    print("=" * 43)

# Fungsi tambahan (bonus)
def get_numeric_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Masukkan angka yang valid.")

# --- PROGRAM UTAMA ---

daftar_nama_barang = []
daftar_harga_barang = []
daftar_jumlah_barang = []

tampilkan_header()

print("--- Masukkan Detail Barang ---")
print("(Ketik 'selesai' di nama barang untuk selesai)")

while True:
    nama = input("Nama Barang: ")
    if nama.lower() == "selesai":
        break

    harga = get_numeric_input("Harga Satuan: Rp ")
    jumlah = get_numeric_input("Jumlah: ")

    daftar_nama_barang.append(nama)
    daftar_harga_barang.append(harga)
    daftar_jumlah_barang.append(int(jumlah))

    print("--- Barang berhasil ditambahkan! ---")

# Setelah selesai input
print("Menghitung total belanja Anda...\n")

subtotal = hitung_subtotal(daftar_harga_barang, daftar_jumlah_barang)
diskon_rp, diskon_persen = hitung_diskon(subtotal)

tampilkan_struk(
    daftar_nama_barang,
    daftar_harga_barang,
    daftar_jumlah_barang,
    subtotal,
    diskon_rp,
    diskon_persen
)