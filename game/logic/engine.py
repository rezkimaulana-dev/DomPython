from . import aturan, bot, pasang


def _teks_kartu(kartu):
    return f"[{kartu[0]}|{kartu[1]}]"


def _teks_langkah(player, kartu, sisi, papan_kosong):
    if kartu is None:
        return f"{player} PASS!"
    teks = f"{player} {_teks_kartu(kartu)}"
    if papan_kosong:
        return teks
    if sisi == "l":
        return f"{teks} KIRI"
    return f"{teks} KANAN"


def _catat_langkah(game, player, kartu, sisi, papan_kosong):
    pembuat_teks = getattr(aturan, "teks_langkah", _teks_langkah)
    aturan.catat(game, pembuat_teks(player, kartu, sisi, papan_kosong))


def _giliran_berikutnya(game, saat_ini):
    daftar_pemain = list(game.get("tangan", {}).keys())
    if saat_ini in daftar_pemain and len(daftar_pemain) > 0:
        posisi = (daftar_pemain.index(saat_ini) + 1) % len(daftar_pemain)
        return daftar_pemain[posisi]
    return saat_ini


def _format_kartu(kartu, ekstra=None):
    data = {
        "kiri": kartu[0],
        "kanan": kartu[1],
        "nilai": (kartu[0], kartu[1]),
        "gambar": f"game/card/{min(kartu[0], kartu[1])}_{max(kartu[0], kartu[1])}.png",
        "terbalik": kartu[0] > kartu[1],
        "balak": kartu[0] == kartu[1],
    }
    if ekstra:
        data.update(ekstra)
    return data


def proses_main_kartu(game, indeks, sisi=None):
    """Memproses langkah Player memainkan kartu pada indeks tertentu.

    Mengembalikan status:
    - "selesai": kartu berhasil dipasang ke papan
    - "pilih_sisi": kartu cocok di kedua sisi dan butuh pilihan sisi ("l"/"r")
    - "gagal": giliran tidak valid, indeks salah, atau kartu/sisi tidak cocok
    """
    if game.get("giliran") != "Player":
        game["pesan"] = "Bukan giliran Player!"
        return "gagal"

    if isinstance(indeks, bool):
        game["pesan"] = "Indeks kartu tidak valid!"
        return "gagal"

    try:
        indeks = int(indeks)
    except (TypeError, ValueError):
        game["pesan"] = "Indeks kartu tidak valid!"
        return "gagal"

    tangan = game["tangan"]["Player"]
    if indeks < 0 or indeks >= len(tangan):
        game["pesan"] = "Indeks kartu tidak valid!"
        return "gagal"

    kartu = tangan[indeks]
    papan_kosong = game["kiri"] is None
    sisi_bersih = sisi.strip().lower() if isinstance(sisi, str) else None

    if papan_kosong:
        sisi_terpilih = sisi_bersih if sisi_bersih in ("l", "r") else "l"
    else:
        daftar_sisi = aturan.taruh_papan(kartu, game["kiri"], game["kanan"])
        if len(daftar_sisi) == 0:
            game["pesan"] = f"{_teks_kartu(kartu)} tidak cocok dengan ujung papan!"
            return "gagal"
        if len(daftar_sisi) == 2:
            if sisi_bersih not in ("l", "r"):
                return "pilih_sisi"
            sisi_terpilih = sisi_bersih
        else:
            if sisi_bersih in ("l", "r") and sisi_bersih != daftar_sisi[0]:
                game["pesan"] = "Sisi pemasangan tidak cocok!"
                return "gagal"
            sisi_terpilih = daftar_sisi[0]

    pasang.pasang_kartu(game, kartu, sisi_terpilih)
    tangan.pop(indeks)
    game["pesan"] = ""
    _catat_langkah(game, "Player", kartu, sisi_terpilih, papan_kosong)
    game["giliran"] = _giliran_berikutnya(game, "Player")
    return "selesai"


def proses_pass(game):
    """Memproses giliran PASS Player ketika tidak ada kartu yang bisa jalan."""
    if game.get("giliran") != "Player":
        game["pesan"] = "Bukan giliran Player!"
        return "gagal"

    tangan = game["tangan"]["Player"]
    if aturan.bisa_jalan(tangan, game["kiri"], game["kanan"]):
        game["pesan"] = "Masih ada kartu yang bisa dimainkan!"
        return "gagal"

    game["pesan"] = ""
    _catat_langkah(game, "Player", None, "", game["kiri"] is None)
    game["giliran"] = _giliran_berikutnya(game, "Player")
    return "selesai"


def _permainan_selesai(game, peserta):
    return aturan.cek_tangan_kosong(game["tangan"], peserta) or aturan.semua_buntu(
        game["tangan"], game["kiri"], game["kanan"], peserta
    )


def jalankan_giliran_cpu(game, peserta):
    """Menjalankan giliran CPU1, CPU2, CPU3 secara berurutan hingga selesai atau buntu."""
    if _permainan_selesai(game, peserta):
        return

    cpu_peserta = [nama for nama in peserta if nama != "Player"]
    for cpu in cpu_peserta:
        if _permainan_selesai(game, peserta):
            return
        game["giliran"] = cpu
        bot.giliran_bot(game, cpu)
        if _permainan_selesai(game, peserta):
            return

    game["giliran"] = "Player"


def siapkan_context(game, peserta, pilih_sisi_indeks=None):
    """Menyusun dictionary context untuk template Django sesuai Kontrak Context Bersama."""
    papan_kosong = game["kiri"] is None
    tangan_raw = game["tangan"]["Player"]
    selesai = _permainan_selesai(game, peserta)

    cpu_list = []
    for nama in peserta:
        if nama == "Player":
            continue
        jumlah = len(game["tangan"][nama])
        cpu_list.append(
            {
                "nama": nama,
                "jumlah_kartu": jumlah,
                "kartu_belakang": range(jumlah),
            }
        )

    papan_kartu = [_format_kartu(kartu) for kartu in game["papan"]]

    tangan_player = []
    for indeks, kartu in enumerate(tangan_raw):
        bisa_main = (
            True
            if papan_kosong
            else aturan.cek_kartu(kartu, game["kiri"], game["kanan"])
        )
        sisi_valid = (
            ["l"]
            if papan_kosong
            else aturan.taruh_papan(kartu, game["kiri"], game["kanan"])
        )
        tangan_player.append(
            _format_kartu(
                kartu,
                {
                    "indeks": indeks,
                    "bisa_main": bisa_main,
                    "sisi_valid": sisi_valid,
                },
            )
        )

    bisa_jalan = aturan.bisa_jalan(tangan_raw, game["kiri"], game["kanan"])

    if selesai:
        poin = {
            nama: aturan.hitung_poin(game["tangan"][nama]) for nama in peserta
        }
        pemenang = aturan.tentukan_pemenang(poin, peserta)
    else:
        poin = {}
        pemenang = None

    indeks_pilih = None
    pilih_sisi_kartu = None
    if pilih_sisi_indeks is not None and not isinstance(pilih_sisi_indeks, bool):
        try:
            kandidat = int(pilih_sisi_indeks)
            if 0 <= kandidat < len(tangan_raw):
                indeks_pilih = kandidat
                pilih_sisi_kartu = tangan_player[kandidat]
        except (TypeError, ValueError):
            indeks_pilih = None

    return {
        "cpu_list": cpu_list,
        "papan_kartu": papan_kartu,
        "tangan_player": tangan_player,
        "bisa_jalan": bisa_jalan,
        "selesai": selesai,
        "poin": poin,
        "pemenang": pemenang,
        "kiri": game["kiri"],
        "kanan": game["kanan"],
        "giliran": game.get("giliran"),
        "riwayat": list(game.get("riwayat", [])),
        "pesan": game.get("pesan", ""),
        "pilih_sisi_indeks": indeks_pilih,
        "pilih_sisi_kartu": pilih_sisi_kartu,
    }
