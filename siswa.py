class Siswa:
    def __init__(self, nama, kelas, nilai):
        self.nama  = nama
        self.kelas = kelas
        self.nilai = nilai
 
    def tampilkan_info(self):
        print(f"Nama  : {self.nama}")
        print(f"Kelas : {self.kelas}")
        print(f"Nilai : {self.nilai}")
 
    def status_kelulusan(self):
        if self.nilai >= 75:
            return "LULUS"
        return "TIDAK LULUS"
 
if __name__ == "__main__":
    s1 = Siswa("Andi", "XI RPL 1", 85)
    s1.tampilkan_info()
    print("Status:", s1.status_kelulusan())