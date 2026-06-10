class Produk:
    def __init__(self, nama, harga, stok):
        self.nama  = nama
        self.harga = harga
        self.stok  = stok
 
    def __str__(self):
        return f"{self.nama} | Rp {self.harga:,} | Stok: {self.stok}"
 
class Toko:
    def __init__(self, nama_toko):
        self.nama_toko = nama_toko
        self.daftar_produk = []
 
    def tambah_produk(self, produk):
        self.daftar_produk.append(produk)
 
    def tampilkan_semua(self):
        print(f"=== {self.nama_toko} ===")
        for produk in self.daftar_produk:
            print(produk)
 
    def cari_produk(self, nama):
        for produk in self.daftar_produk:
            if produk.nama.lower() == nama.lower():
                return produk
        return None
 
if __name__ == "__main__":
    toko = Toko("Toko Budi")
    toko.tambah_produk(Produk("Pensil", 2000, 100))
    toko.tambah_produk(Produk("Buku Tulis", 8000, 50))
    toko.tambah_produk(Produk("Penghapus", 3000, 75))
    toko.tampilkan_semua()