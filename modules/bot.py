from random import choice
from modules.aturan import taruh_papan,teks_langkah,catat
from modules.pasang import pasang_kartu



# mengeumpulkan langkah yang mungkin dimainkan players
# hasil berupa list berisi kartu, jika kosong maka harus PASS
def cari_pilihan(game, player):
    pilihan = []
    for kartu in game["tangan"][player]:
        if game["kiri"] is None:
            sisi = ["l"]
        else:
            sisi = taruh_papan(kartu, game["kiri"],game["kanan"])

    if len(sisi) > 0:
        pilihan.append((kartu, sisi[0]))
    return pilihan

# Strategi bot pertama
# bot membaung katu dengan nilai tertinggi dulu
def pilih_terbesar(pilihan):
    terbaik = pilihan[0]
    poin_terbaik = terbaik[0][0] + terbaik[0][1]
    for pilih in pilihan:
        kartu = pilih[0]
        poin = kartu[0] + kartu[1]
        if poin > poin_terbaik:
            poin_terbaik = poin
            terbaik = pilih
    return terbaik

# strategy bot kedua
# memilih kartu secara acak
def pilih_acak(pilihan):
    return choice(pilihan)

# menjalankan bot saat gilirannya
def giliran_bot(game, player):
    papan_kosong = game["kiri"] is None
    pilihan = cari_pilihan(game, player)

    if len(pilihan) == 0:
        catat(game, teks_langkah(player, None, "",papan_kosong))
        return

    if player == "CPU1":
        terpilih = pilih_terbesar(pilihan)
    else:
        terpilih = pilih_acak(pilihan)

    kartu = terpilih[0]
    sisi = terpilih[1]
    pasang_kartu(game, kartu, sisi)
    game["tangan"][player].remove(kartu)
    catat(game, teks_langkah(player, kartu, sisi, papan_kosong))