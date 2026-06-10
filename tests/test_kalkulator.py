import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
 
from kalkulator import tambah, kurang, kali, bagi
 
def test_tambah():
    assert tambah(2, 3) == 5
    assert tambah(-1, 1) == 0
    print("test_tambah: LULUS")
 
def test_kurang():
    assert kurang(10, 4) == 6
    assert kurang(0, 5) == -5
    print("test_kurang: LULUS")
 
def test_bagi_nol():
    hasil = bagi(10, 0)
    assert hasil == "Error: tidak bisa dibagi nol"
    print("test_bagi_nol: LULUS")
 
if __name__ == "__main__":
    test_tambah()
    test_kurang()
    test_bagi_nol()
    print("Semua tes lulus!")