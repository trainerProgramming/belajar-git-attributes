def format_rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")
 
def hitung_diskon(harga, persen_diskon):
    diskon = harga * (persen_diskon / 100)
    return harga - diskon
 
def rata_rata(daftar_nilai):
    if not daftar_nilai:
        return 0
    return sum(daftar_nilai) / len(daftar_nilai)
 
if __name__ == "__main__":
    print(format_rupiah(150000))
    print("Setelah diskon 20%:", format_rupiah(hitung_diskon(150000, 20)))
    print("Rata-rata nilai   :", rata_rata([80, 90, 75, 85, 95]))