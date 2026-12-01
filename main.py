import modules.aturan as aturan
import modules.tampilan as tampilan
import modules.pasang as pasang
import modules.bot as bot


peserta = ["Player", "CPU1", "CPU2"]    # jumlah peserta ada 3
paket_kartu = []                        # paket kartu kosongan yang akan di isi oleh dek kartu
bagian = {}                             # bagian yang akan di bungkus oleh key tangan dan berisi kartu player

## TODO : membuat dictionary game terlebih dahulu
# buat kartu pakai buat_dek() dari module aturan, lalu buat dict game dimana di bagian tangan pakai bagi_kartu() untuk di bagian ke setiap player
# setelah selesai return dict gamenya agar siap di pakai di permainan
def buat_game():
    dek = aturan.buat_dek(paket_kartu)
    game = {
        "papan": [],                                       # kartu yang sudah terpasang
        "kiri": None,                                      # angka ujung atas (None = papan kosong)
        "kanan": None,                                     # angka ujung bawah
        "tangan": aturan.bagi_kartu(peserta, dek, bagian), # dict: nama pemain -> list kartu
        "giliran": "Player",                               # pertama kali jalan adalah Player
        "riwayat": [],                                     # 3 langkah terakhir
        "pesan": "",                                       # pesan kesalahan untuk ditampilkan
    }
    return game

## TODO : meminta pilihan kartu dari player (kita)
# ada pilihan q untuk quit, lalu tingkat kedua ada mendeteksi selain dari angka (isdigit) makak tidak di terima inputannya
# kalo sudah di pilih tinggal return angka (indeks kartu ke) yang di pilih
def minta_pilihan(jumlah_kartu):
    try:
        teks = input(" Pilih indeks (q = keluar): ")
        if teks == "q" or teks == "Q":
            return "q"
        angka = int(teks)
        if angka < 0 or angka >= jumlah_kartu:
            return "salah"
        return angka
    except ValueError:
        return "salah"

## TODO : misalkan kiri dan kanan di papan itu sama keduanya dalam 1 kartu
# misal kiri : 2 lalu kanan : 5, dan kartu kita yang di pilih [2|5]
# makak minta sisi (r) untuk kanan, dan (l) untuk kiri, selain itu paksa ulangi pilihan
# lalu return pilihan sisi yang di pilih
def minta_sisi():
    sisi = input(" Pasang di kiri (l) atau kanan (r)? ").lower()
    while sisi != "l" and sisi != "r":
        sisi = input(" Ketik 'l' atau 'r': ").lower()
    return sisi

## TODO : giliran player main
# pertama ambil kartu player dari game["tangan"], lalu cek papan_kosong (kiri is None) untuk tahu ini kartu pertama atau bukan
# tampilkan kartu pakai cetak_tangan() dengan True agar indeks [0] [1] dst ikut muncul
# fungsi mereturn string status ke main():
# "selesai" = giliran terpakai (main atau PASS), "ulang" = input salah, "keluar" = player pilih q
# terkahir pasang kartu ke papan, buang dari tangan, lalu catat ke riwayat
def giliran_player(game):
    tangan = game["tangan"]["Player"]
    papan_kosong = game["kiri"] is None
    tampilan.garis("KARTU ANDA")
    print()
    tampilan.cetak_tangan(tangan, True, game["kiri"], game["kanan"])

    # kalau tidak ada satupun kartu yang cocok (dicek pakai bisa_jalan()), otomatis PASS
    # catat PASS ke riwayat lalu return "selesai" supaya giliran pindah ke CPU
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

    # kalau papan kosong, sisi tidak penting (pasang_kartu() otomatis pakai pasang_pertama())
    # kalau tidak kosong, tanya taruh_papan() kartu ini bisa ke sisi mana
    if papan_kosong:
        sisi = "k"
    else:
        daftar_sisi = aturan.taruh_papan(kartu, game["kiri"], game["kanan"])
        # 0 sisi = kartu tidak cocok dengan ujung papan, kasih pesan lalu ulang
        if len(daftar_sisi) == 0:
            game["pesan"] = aturan.teks_kartu(kartu) + " tidak cocok dengan ujung papan!"
            return "ulang"
        # 2 sisi = cocok di kiri dan kanan, jadi player harus memilih sendiri lewat minta_sisi()
        elif len(daftar_sisi) == 2:
            sisi = minta_sisi()
        # 1 sisi = otomatis pakai satu-satunya sisi yang cocok
        else:
            sisi = daftar_sisi[0]

    pasang.pasang_kartu(game, kartu, sisi)
    tangan.remove(kartu)
    aturan.catat(game, aturan.teks_langkah("Player", kartu, sisi, papan_kosong))
    return "selesai"


## TODO : fungsi utama yang menjalankan seluruh permainan
# buat game dulu pakai buat_game(), lalu loop terus selama belum ada pemain yang kartunya habis cek_tangan_kosong()
# setiap putaran bersihkan layar, tampilkan header dan papan, lalu tampilkan pesan error kalau ada
# setelah pesan ditampilkan, langsung dikosongkan lagi agar tidak muncul terus di putaran berikutnya
def main():
    game = buat_game()
    while aturan.cek_tangan_kosong(game["tangan"], peserta) == False:
        tampilan.bersihkan_layar()
        tampilan.cetak_header(game)
        tampilan.cetak_papan(game)

        if game["pesan"] != "":
            print(" ! " + game["pesan"])
            game["pesan"] = ""

        # kalau semua pemain sudah tidak bisa jalan semua_buntu() berarti game blocked (gaple)
        # break keluar dari loop supaya langsung ke penghitungan poin
        if aturan.semua_buntu(game["tangan"], game["kiri"], game["kanan"], peserta):
            print(" GAME BLOCKED (GAPLE) - jalan buntu")
            input(" Tekan Enter untuk melihat hasil...")
            break

        # giliran Player
        if game["giliran"] == "Player":
            hasil = giliran_player(game)
            if hasil == "keluar":
                print(" Keluar dari permainan.")
                return
            if hasil == "selesai":
                game["giliran"] = aturan.giliran_selanjutnya(game["giliran"],peserta)
        # giliran CPU
        else:
            bot.giliran_bot(game, game["giliran"])
            game["giliran"] = aturan.giliran_selanjutnya(game["giliran"],peserta)

    # permainan selesai (kartu habis atau buntu) hitung poin sisa kartu tiap pemain
    # lalu tentukan pemenang (poin terkecil) dan tampilkan hasil akhir
    poin = {}
    for nama in peserta:
        poin[nama] = aturan.hitung_poin(game["tangan"][nama])
    pemenang = aturan.tentukan_pemenang(poin, peserta)
    tampilan.cetak_hasil(game, poin, pemenang, peserta)

main()