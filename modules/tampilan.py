import os
import platform
from modules.aturan import cek_kartu

LEBAR_GARIS = 44   # panjang garis maksimal
MAKS_LEBAR = 70    # Lebar maksimal satu baris papan

## TODO : membersihkan layar console atau terminal
# jika windows maka perintahnya cls jika powershell atau os lain maka clear
def bersihkan_layar():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

## TODO : membuat garis judul di layar console atau terminal
# contoh :  — PAPAN ———————————————————————————————————
# atau kosongan nama jadi : ———————————————————————————————————
def garis(judul=""):
    if judul == "":
        print(" " + "—" * LEBAR_GARIS)
    else:
        sisa = LEBAR_GARIS - len(judul) - 3     # LEBAR GARIS - panjang judul - penyesuaian manual
        print(" — " + judul + " " + "—" * sisa)

## TODO : desain kartu berdiri di papan
# memakai ascii atas : ┌───┐ ,tengah : ├───┤ ,bawah: └───┘
# untuk yang ujung akan pakai atas : ╔═══╗ ,tengah : ╠═══╣ ,bawah : ╚═══╝
def kartu_berdiri(kartu, ujung): 
    a = kartu[0]
    b = kartu[1]
    if ujung:
        return ["╔═══╗", f"║ {a} ║", "╠═══╣", f"║ {b} ║", "╚═══╝"]
    return ["┌───┐", f"│ {a} │", "├───┤", f"│ {b} │", "└───┘"]

## TODO : desain kartu rebahan di papan
# memakai ascii atas : ┌───┬───┐ , bawah: └───┴───┘
# untuk yang ujung akan pakai atas : ╔═══╦═══╗ , bawah: ╚═══╩═══╝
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


## TODO : menentukan kartu jika balak atau sama, akan berdiri tapi jika tidak, maka akan rebahan
# menggunakan perbandingan unit kartu yang dimana indeks (0) dan (1) di bandingkan
def kartu_papan(kartu, ujung):
    if kartu[0] == kartu[1]:
        return kartu_berdiri(kartu, ujung)
    return kartu_rebahan(kartu, ujung)

## TODO : memberikan gap tampilan kartu di kartu anda
# kenapa 5 karena kiri dan kanan ujung (2+) jadi hanya 5 saja
def cetak_baris_kartu(daftar):
    for r in range(5):
        baris = " "
        for gambar in daftar:
            baris = baris + gambar[r] + " "
        print(baris)

## TODO : mmebuat papan permainan dimana kondisi awal papan kosong (nanti di awali dari kiri jika ada kartu)
# buat papan terlebih dahulu dan judulnya pakai garis(), loop jumlah isi papan dan tentukan ujung (kiri = 0, dan kanan pakai len() - 1)
# ukur lebar kartu (rebahan = 9 dan berdiri = 5) jika maks terpenuhi atau karakter lebih dari maks maka kartu akan di print kebawah
# dan bagian akhir ada cetak value dari key kanan dan kiri dari dictionary game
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

## TODO : mencetak kartu player dan menampilkan indeks setiap kartu
# bagian awal cek apakah kartu player kosong, lalu jika tidak masuk ke perulangan untuk menampilkan kartu player yang dibungkus oleh list daftar
# semua kartu wajib berdiri dan tidak boleh rebahan, dan terakhir menampilkan indeks keberapa kartu berada
def cetak_tangan(tangan, tampilkan_indeks, kiri=None, kanan=None):
    if len(tangan) == 0:
        print(" - ")
        return

    daftar = []
    for kartu in tangan:
        # kalau papan masih kosong pakai (kiri is none)
        bisa_dimainkan = kiri is None or cek_kartu(kartu, kiri, kanan)
        daftar.append(kartu_berdiri(kartu, bisa_dimainkan))

    cetak_baris_kartu(daftar)

    if tampilkan_indeks:
        baris = " "
        for i in range(len(tangan)):
            baris = baris + " " + "[" + str(i) + "]" + "  "
        print(baris)

    print()

## TODO : mencetak header game domino dan history player
# pertama cetak judul game, lalu cetak giliran main, jumlah kartu cpu1 dan cpu2, dan riwayat pemain dalam 1 putaran
def cetak_header(game):
    print(" DOMPYTHON - DOMINO GAME")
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

## TODO : mencetak permainan berakhir/selesai dan menampilkan status pertandingan
# pertama cetak papannya agar tahu finish dimana, lalu loop sisa poin (jumalahan setiap kartu player)
# terakhir menentunkan siapa pemenangnya 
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
    elif pemenang == "Seri!":
        print(" = SERI")
    else:
        print(" ✕ " + pemenang + " MENANG!")
    garis()