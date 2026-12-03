from random import choice
from time import sleep
from modules.aturan import taruh_papan,teks_langkah,catat
from modules.pasang import pasang_kartu

## TODO : mencari pilihan kartu oleh otak CPU
# pertama loop dulu semua tangan di kartu CPU, lalu jika bagian kiri itu None, maka taruh ke sisi left atau kiri
# jika kondisi tidak None, maka pakai fungsi dari module aturan, yaitu taruh_papan()
# dan juga return tampungan semua kartu yang bisa jalan di list => [] pilihan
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

## TODO : strategi 1 botnya adalah memilih bagian terbesar dari pilihan kartu yang tersedia (dari fungsi cari_pilihan())
# terbaik di awal pakai indeks pertama yaitu (0), lalu jumlahkan dari kartu terbaik dan tampung di poin terbaik
# dan melakukan perbandingan ke setiap unit kartu menggunakan perulangan (for in)
# returnnya adalah kartu paling besar atau terbaik dengan tipe data tuple contoh (6 ,5) 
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

# TODO : strategi 2 menggunakan pilihan acak, dengan module dari random
# random() memiliki satu parameter yang harus di isi data seperti list => []
# returnnya maka akan terpilih kartu acak
def pilih_acak(pilihan):
    return choice(pilihan)

# TODO : bot jalan, mulai dari mencari kartu memilih kartu dengan 2 strategi
# strategi 1 pilihan kartu terbesar (CPU1), strategi 2 pilihan acak (CPU2)
# jika pilihan tidak ada maka catat dulu ke riwayat (kondisi PASS), dan jika ada pasang kartu dan sisi yang terpilih menggunakan fungsi dari module pasang
# lalu hapus kartu di tangan playernya, dan catat riyawat permainan 
def giliran_bot(game, player):
    papan_kosong = game["kiri"] is None
    pilihan = cari_pilihan(game, player)
    sleep(0.5)
    print(player + " Melihat kartu...")
    if len(pilihan) == 0:
        sleep(1.5)
        print(player + " PASS!")
        sleep(2.5)
        catat(game, teks_langkah(player, None, "",papan_kosong))
        return
    sleep(0.5)
    print(player + " Memilih kartu...")
    sleep(2.5)
    if player == "CPU1":
        terpilih = pilih_terbesar(pilihan)
    else:
        terpilih = pilih_acak(pilihan)

    kartu = terpilih[0]
    sisi = terpilih[1]
    pasang_kartu(game, kartu, sisi)
    game["tangan"][player].remove(kartu)
    catat(game, teks_langkah(player, kartu, sisi, papan_kosong))