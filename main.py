import modules.aturan as aturan
import modules.tampilan as tampilan
import modules.pasang as pasang
import modules.bot as bot

peserta = ["Player", "CPU1", "CPU2"]
paket_kartu = []
bagian = {}


def buat_game():
    dek = aturan.buat_dek(paket_kartu)
    game = {
        "papan": [], # kartu yang sudah terpasang
        "kiri": None, # angka ujung atas (None = papan kosong)
        "kanan": None, # angka ujung bawah
        "tangan": aturan.bagi_kartu(peserta, dek, bagian), # dict: nama pemain -> list kartu
        "giliran": "Player", # pertama kali jalan adalah Player
        "riwayat": [], # 3 langkah terakhir
        "pesan": "", # pesan kesalahan untuk ditampilkan
    }
    return game

def minta_pilihan(jumlah_kartu):
    teks = input(" Pilih indeks (q = keluar): ")
    if teks == "q" or teks == "Q":
        return "q"
    if teks.isdigit() == False:
        return "salah"
    angka = int(teks)
    if angka >= jumlah_kartu:
        return "salah"
    return angka

def minta_sisi():
    sisi = input(" Pasang di kiri (l) atau kanan (r)? ").lower()
    while sisi != "l" and sisi != "r":
        sisi = input(" Ketik 'l' atau 'r': ").lower()
    return sisi

def giliran_player(game):
    """Hasil:
    'selesai' = giliran player sudah dipakai (main atau PASS)
    'ulang'   = input salah, player mengulang
    'keluar'  = player memilih keluar"""
    tangan = game["tangan"]["Player"]
    papan_kosong = game["kiri"] is None
    tampilan.garis("KARTU ANDA")
    print()
    tampilan.cetak_tangan(tangan, True)
    # Tidak ada kartu cocok -> PASS
    if aturan.bisa_jalan(tangan, game["kiri"], game["kanan"]) == False:
        print(" Tidak ada kartu yang cocok, giliran dilewati (PASS).")
        input(" Enter untuk lanjut...")
        aturan.catat(game, aturan.teks_langkah("Player", None, "", papan_kosong))
        return "selesai"
    pilihan = minta_pilihan(len(tangan))
    if pilihan == "q":
        return "keluar"
    if pilihan == "salah":
        game["pesan"] = "Indeks tidak valid!"
        return "ulang"
    kartu = tangan[pilihan]
    if papan_kosong:
        sisi = "k"
    else:
        daftar_sisi = aturan.taruh_papan(kartu, game["kiri"], game["kanan"])
        if len(daftar_sisi) == 0:
            game["pesan"] = aturan.teks_kartu(kartu) + " tidak cocok dengan ujung papan!"
            return "ulang"
        elif len(daftar_sisi) == 2:
            sisi = minta_sisi()
        else:
            sisi = daftar_sisi[0]
    pasang.pasang_kartu(game, kartu, sisi)
    tangan.remove(kartu)
    aturan.catat(game, aturan.teks_langkah("Player", kartu, sisi, papan_kosong))
    return "selesai"

def main():
    game = buat_game()
    while aturan.cek_tangan_kosong(game["tangan"], peserta) == False:
        tampilan.bersihkan_layar()
        tampilan.cetak_header(game)
        tampilan.cetak_papan(game)

        if game["pesan"] != "":
            print(" ! " + game["pesan"])
            game["pesan"] = ""

        if aturan.semua_buntu(game["tangan"], game["kiri"], game["kanan"], peserta):
            print(" GAME BLOCKED (GAPLE) - jalan buntu")
            input(" Tekan Enter untuk melihat hasil...")
            break

        if game["giliran"] == "Player":
            hasil = giliran_player(game)
            if hasil == "keluar":
                print(" Keluar dari permainan.")
                return
            if hasil == "selesai":
                game["giliran"] = aturan.giliran_selanjutnya(game["giliran"],peserta)
        else:
            bot.giliran_bot(game, game["giliran"])
            game["giliran"] = aturan.giliran_selanjutnya(game["giliran"],peserta)
    poin = {}
    for nama in peserta:
        poin[nama] = aturan.hitung_poin(game["tangan"][nama])
    pemenang = aturan.tentukan_pemenang(poin, peserta)
    tampilan.cetak_hasil(game, poin, pemenang, peserta)

main()