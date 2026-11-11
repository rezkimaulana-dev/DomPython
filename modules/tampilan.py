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


def cetak_papan(game):
    papan = game["papan"]
    garis("PAPAN")

    if len(papan) == 0:
        print()
        print("    (kosong - mainkan kartu pertama)")
        print()
    else:
        baris_kartu = []
        lebar_sekarang = 0

        for i in range(len(papan)):
            ujung = (i == 0 or i == len(papan) - 1)
            gambar = kartu_papan(papan[i], ujung)
            lebar_kartu = len(gambar[0]) + 1

            if lebar_sekarang + lebar_kartu > MAKS_LEBAR and len(baris_kartu) > 0:
                print()
                cetak_baris_kartu(baris_kartu)
                baris_kartu = []
                lebar_sekarang = 0

            baris_kartu.append(gambar)
            lebar_sekarang = lebar_sekarang + lebar_kartu

        print()
        cetak_baris_kartu(baris_kartu)
        print()
        print(f"KIRI : {game['kiri']} | KANAN : {game['kanan']}")
    garis()

def cetak_tangan(tangan, tampilkan_indeks):
    if len(tangan) == 0:
        print(" - ")
        return

    daftar = []
    for kartu in tangan:
        daftar.append(kartu_berdiri(kartu, False))
    cetak_baris_kartu(daftar)

    if tampilkan_indeks:
        baris = " "
        for i in range(len(tangan)):
            baris = baris + " " + "[" + str(i) + "]" + "  "
        print(baris)

    print()

def cetak_header(game):
    print(" DOMINO GAPLE")
    garis()
    print(" giliran : " + game["giliran"])
    print(" CPU1    : " + str(len(game["tangan"]["CPU1"])) + " kartu")
    print(" CPU2    : " + str(len(game["tangan"]["CPU2"])) + " kartu")
    if len(game["riwayat"]) == 0:
        print(" terakhir: -")
    else:
        print(" terakhir:")
        for teks in game["riwayat"]:
            print("  " + teks)
    garis()

def cetak_hasil(game, poin, pemenang, peserta):
    bersihkan_layar()
    print(" PERMAINAN SELESAI")
    garis()
    cetak_papan(game)
    for nama in peserta:
        garis("SISA " + nama + " (" + str(poin[nama]) + " poin)")
        cetak_tangan(game["tangan"][nama], False)
    garis()
    if pemenang == "Player":
        print(" ★ ANDA MENANG!")
    elif pemenang == "seri":
        print(" = SERI")
    else:
        print(" ✕ " + pemenang + " MENANG")
    garis()