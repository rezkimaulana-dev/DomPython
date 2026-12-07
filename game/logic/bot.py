from random import choice
from time import sleep
from .aturan import taruh_papan,teks_langkah,catat
from .pasang import pasang_kartu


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


def pilih_acak(pilihan):
    return choice(pilihan)


def giliran_bot(game, player):
    papan_kosong = game["kiri"] is None
    pilihan = cari_pilihan(game, player)

    if len(pilihan) == 0:
        catat(game, teks_langkah(player, None, "", papan_kosong))
        return

    if player == "CPU1":
        terpilih = pilih_terbesar(pilihan)
    elif player == "CPU2":
        strategi = [pilih_acak, pilih_terbesar]
        terpilih = choice(strategi)(pilihan)
    else:
        terpilih = pilih_acak(pilihan)

    kartu = terpilih[0]
    sisi = terpilih[1]
    pasang_kartu(game, kartu, sisi)
    game["tangan"][player].remove(kartu)
    catat(game, teks_langkah(player, kartu, sisi, papan_kosong))