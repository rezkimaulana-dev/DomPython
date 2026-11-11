from random import shuffle

def buat_dek(dek):
    for angka_kiri in range(7):
        for angka_kanan in range (angka_kiri, 7):
            dek.append((angka_kanan, angka_kiri))
    return dek

def acak_dek(dek):
    shuffle(dek)
    return dek

def bagi_kartu(peserta, kartu, bagian):
    dek = acak_dek(kartu)
    awal = 0
    for anggota in peserta:
        bagian[anggota] = dek[awal:awal + 7]
        awal = awal + 7
    return bagian

def cek_kartu(kartu,kiri,kanan):
    ujung = {kiri,kanan}
    if kartu[0] in ujung or kartu[1] in ujung:
        return True
    return False

def bisa_jalan(tangan,kiri,kanan):
    if kiri is None:
         return True
    for kartu in tangan:
        if cek_kartu(kartu,kiri,kanan):
                  return True
        return False

def taruh_papan(kartu,kiri,kakan):
    #r = sisi akiri; l = sisi kakan/kanan
    sisi=[]
    if kiri in kartu:
       sisi.append("l")
    if kakan in kartu:
       sisi.append("r")
    return sisi

def giliran_selanjutnya(player,peserta):
    #player ada -> Player, CPU1, CPU2
    posisi = peserta.index(player)
    posisi = (posisi + 1) % 3
    return peserta[posisi]

def cek_tangan_kosong(tangan,peserta):
    #retun true jika player kartunya habis
    for player in peserta:
        if len(tangan[player]) == 0:
            return True
    return False

def semua_buntu(tangan,kiri,kanan,peserta):
    #return true jika semua player tidak ada yang bisa jalan
    for player in peserta:
        if bisa_jalan(tangan[player], kiri, kanan):
            # print("status", bisa_jalan(tangan[player], kiri, kanan))
            return False
        # print("status", bisa_jalan(tangan[player], kiri, kanan))
    return True

def hitung_poin(tangan_player):
    total = 0
    for kartu in tangan_player:
        total = total + kartu[0] + kartu[1]
    return total

def tentukan_pemenang(poin, peserta):
    #poin terkecil menang, kondisi ada nama pemenang dan seri jika poin terkecil sama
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


# tampilan
def teks_kartu(kartu):
    # mengubah kartu dari (0|0) -> ⌈0|0⌋
    return "[]" + str(kartu[0]) + "|" + str(kartu[1]) + "]"

def teks_langkah(player, kartu ,sisi, papan_kosong):
    if kartu is None:
        return player + " PASS!"
    teks = player + " " + teks_kartu(kartu)
    if papan_kosong:
        return teks
    if sisi == "a":
        return teks + " KIRI"
    return teks + " KANAN"

def catat(game, teks):
    #menyimpan ke history
    game["riwayat"].append(teks)
    if len(game["riwayat"]) > 3:
        game["riwayat"].pop(0)