from random import choice
from .aturan import taruh_papan, teks_langkah, catat
from .pasang import pasang_kartu


def _hapus_kartu_tangan(tangan, kartu):
    """Hapus kartu dari tangan meski terjadi perbedaan tipe list vs tuple."""
    if kartu in tangan:
        tangan.remove(kartu)
        return
    target = (kartu[0], kartu[1])
    target_terbalik = (kartu[1], kartu[0])
    for item in tangan:
        if (item[0], item[1]) in (target, target_terbalik):
            tangan.remove(item)
            return


def cari_pilihan(game, player):
    pilihan = []
    for kartu in game["tangan"][player]:
        if game["kiri"] is None:
            sisi = ["l"]
        else:
            sisi = taruh_papan(kartu, game["kiri"], game["kanan"])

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
    """Jalankan satu giliran bot (CPU) dan perbarui papan, tangan, serta riwayat."""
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

    kartu, sisi = terpilih
    pasang_kartu(game, kartu, sisi)
    _hapus_kartu_tangan(game["tangan"][player], kartu)
    catat(game, teks_langkah(player, kartu, sisi, papan_kosong))