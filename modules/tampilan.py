import os
import platform

LEBAR_GARIS = 44   # panjang garis maksimal
MAKS_LEBAR = 70    # Lebar maksimal satu baris papan

# membersihkan Layar terminal antara cls atau clear
def bersihkan_layar():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

# membuat garis headline pada judul
def garis(judul=""):
    if judul == "":
        print(" " + "-" * LEBAR_GARIS)
    else:
        sisa = LEBAR_GARIS - len(judul) - 4
        print(" — " + judul + " " + "-" * sisa)