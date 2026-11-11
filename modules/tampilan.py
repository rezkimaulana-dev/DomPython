import os
import platform

LEBAR_GARIS = 44   # panjang garis maksimal
MAKS_LEBAR = 70    # Lebar maksimal satu baris papan

def bersihkan_layar():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def garis(judul=""):
    if judul == "":
        print(" " + "-" * LEBAR_GARIS)
    else:
        sisa = LEBAR_GARIS - len(judul) - 4
        print(" — " + judul + " " + "-" * sisa)

def kartu_berdiri(kartu, ujung): 
    a = kartu[0]
    b = kartu[1]
    if ujung:
        return ["╔═══╗", f"║ {a} ║", "╠═══╣", f"║ {b} ║", "╚═══╝"]
    return ["┌───┐", f"│ {a} │", "├───┤", f"│ {b} │", "└───┘"]

def kartu_rebahan(kartu, ujung):
    a = kartu[0]
    b = kartu[1]
    kosong = " " * 9
    if ujung:
        kiri = "╔═══╦═══╗"
        tengah = f"║ {a} ║ {b} ║"
        kanan = "╚═══╩═══╝"
    else:
        kiri = "┌───┬───┐"
        tengah = f"│ {a} │ {b} │"
        kanan = "└───┴───┘"
    return [kosong, kiri, tengah, kanan, kosong]

def kartu_papan(kartu, ujung):
    if kartu [0] == kartu [1]:
        return kartu_berdiri(kartu, ujung)
    return kartu_rebahan(kartu, ujung)

def cetak_baris_kartu(daftar):
    for r in range(5):
        baris = " "
        for gambar in daftar:
            baris = baris + gambar[r] + " "
        print(baris)