from random import shuffle


## TODO : membuat kartu sebanyak 28 kartu (standar domino) dengan menggunakan for nested
# hasilnya akan seperti ini [(0,0) ,(0,1), dst...] dimana ada list => [] yang berisi data unit tuple => ()
# dan mereturn data list => []
def buat_dek(dek):
    for angka_kiri in range(7):
        for angka_kanan in range (angka_kiri, 7):
            dek.append((angka_kanan, angka_kiri))
    return dek

## TODO : mengacak kartu2/dek menggunakan fungsi shuffle dari module random
# shuffle() memiliki satu parameter yang harus di isi data list => []
# lalu mereturn list => [] hasil acakan
def acak_dek(dek):
    shuffle(dek)
    return dek

## TODO : bagi kartu ke setiap pemain (pemain di bungkus pakai dict) sebanyak 7 kartu 
# artinya 3 pemain x 7 kartu = 21 kartu, dan sisa kartunya di abaikan saja
# format akhirnya contoh "Player" : [(0,0) ,(0,1), dst...]
# dibungkus dengan dict baru yang keynya adalah tangan
def bagi_kartu(peserta, kartu, bagian):
    dek = acak_dek(kartu)
    awal = 0
    for anggota in peserta:
        bagian[anggota] = dek[awal:awal + 7]
        awal = awal + 7
    return bagian

## TODO : cek kartu ini betugas mengecek satu unit kartu di bandingkan dengan kartu bisa jalan di papan
# contoh kartu di papan r (kanan) : 2 dan l (kiri) : 4, satu aja selaras di bagian kartu ini artinya kartu bisa jalan
# setiap unit data berbentuk tuple misal (1, 2) artinya index 0 dan 1, (0) kiri dan (1) kanan ini di bandikan dengan set => {} yang membungkus kiri dan kanan
# return akan bernilai boolean (true/false) karena pilihannya bisa atau tidak
def cek_kartu(kartu,kiri,kanan):
    ujung = {kiri,kanan}
    if kartu[0] in ujung or kartu[1] in ujung:
        return True
    return False

## TODO : bisa jalan ini meng-loop (for in) data kartu lalu di cek perunit menggunakan fungsi cek_kartu() tadi
# alasan kiri is None artinya kiri menjadi patokan awal (papan kosong) [karena kan terminal itu dari kiri]
# hasil akhirnya akan mereturn nilai boolean (true/false) karena pilihannya bisa atau tidak
def bisa_jalan(tangan,kiri,kanan):
    if kiri is None:
         return True
    for kartu in tangan:
        if cek_kartu(kartu,kiri,kanan):
                  return True
    return False

## TODO : menaruh kartu di papan nantinya berfungsi memilih posisi kartu akan diletakan di mana
# dan menggunakan list => [] untuk hasil returnnya
def taruh_papan(kartu,kiri,kanan):
    #l = sisi kiri; r = sisi kakan/kanan
    sisi=[]
    if kiri in kartu:
       sisi.append("l")
    if kanan in kartu:
       sisi.append("r")
    return sisi

## TODO : mnegecek giliran selanjutnya menentukan siapa yang akan jalan selanjutnya
# alasan posisi rumusnya  (posisi + 1) % 4, misalkan peserta sudah ke-4 di modulo agar balik ke 1 (bukan 0)
# dibanding menggunakan if else, ini lebih efesien dan ringkas
# bagian return akan megnhasilkan posisi index (misal : posisi[1]/posisi[3])
def giliran_selanjutnya(player,peserta, jumlah_pemain=4):
    posisi = peserta.index(player)
    posisi = (posisi + 1) % jumlah_pemain
    return peserta[posisi]

## TODO : mengecek setiap (pakai for in) kartu pemain apakah sudah habis
# fungsi akan mereturn nilai boolean (true/false) karena pilihannya ada atau tidak ada 
def cek_tangan_kosong(tangan,peserta):
    for player in peserta:
        if len(tangan[player]) == 0:
            return True
    return False

## TODO : mengecek setiap (pakai for in) player tidak ada yang bisa jalan kartunya maka permainan berakhir
# fungsi juga akan mereturn nilai boolean (true/false) karena pilihannya ada atau tidak ada
def semua_buntu(tangan,kiri,kanan,peserta):
    for player in peserta:
        if bisa_jalan(tangan[player], kiri, kanan):
            return False
    return True

## TODO : menghitung sisa angka2 kartu di pemain
# karena setiap unit data berbentu tuple (1, 2) artinya index 0 dan 1, (0) kiri dan (1) kanan
# misal player ada kartu [1|2] [3|5] maka  jumlahkan semua jadi 1+2 = 3, lalu 3+5 = 8,dan 3+8 = 11
# returnnya jelas adalah total poinnya   
def hitung_poin(tangan_player):
    total = 0
    for kartu in tangan_player:
        total = total + kartu[0] + kartu[1]
    return total

## TODO : menentukan pemenang berdasarkan poin dari fungsi hitung_poin()
# jadi disini akan di bandingkan lagi setiap pemain siapa yang terkecil
# terkecil pasti bernilai tinggi (999) dulu agar pemanding jalan dan terkecil di tindih nilainya dengan poin player
# nilai terkecil alhasil jika di bandingkan berulang, akan menghasilkan nilai paling kecil di antara player
# dan penetapan pemenang harus memikirkan lagi karena bisa saja seri, mengetahuinya menggunakan jumlah, jika jumlah lebih dari 1 saja maka seri
# hasil return akan menghasilkan nama pemain atau seri
def tentukan_pemenang(poin, peserta):
    terkecil = 999
    for player in peserta:
        if poin[player] < terkecil:
            terkecil = poin[player]

    pemenang = ""
    jumlah = 0 
    for player in peserta:
        if poin[player] == terkecil:
            jumlah = jumlah + 1
            pemenang = player

    if jumlah > 1:
        return "Seri!"
    return pemenang


## TODO : menampilkan teks kartu di bagian riwayat permainan 
# karena unit kartu pasti indexnya 0 dan 1 maka returnnya tinggal pakai kartu[index]
# def teks_kartu(kartu):
#     return "[" + str(kartu[0]) + "|" + str(kartu[1]) + "]"

## TODO : menampilkan kondisi jalan si player di kiri/kanan/pass
# jika kartu tidak ada artinya pass, dan pemilihan sisi nanti akan di atur oleh fungsi taruh_papan()
# contoh return akan seperti ini "Player [1|2] KANAN" atau "CPU1 [0|3] KIRI" atau "CPU2 PASS!" 
# def teks_langkah(player, kartu ,sisi, papan_kosong):
#     if kartu is None:
#         return player + " PASS!"
#     teks = player + " " + teks_kartu(kartu)
#     if papan_kosong:
#         return teks
#     if sisi == "l":
#         return teks + " KIRI"
#     return teks + " KANAN"

## TODO : mencatat riwayat jalan permainan 
# karena jumlah pemain = 3, artinya jika sudah 3x riwayat maka data index pertama akan di hapus pakai pop()
# mirip konsep FIFO
def catat(game, teks, jumlah_pemain=4):
    game["riwayat"].append(teks)
    if len(game["riwayat"]) > jumlah_pemain:
        game["riwayat"].pop(0)