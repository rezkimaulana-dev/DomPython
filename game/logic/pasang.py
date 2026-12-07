from collections import namedtuple

InfoKartu = namedtuple("InfoKartu", ["file", "balak"])


def _salin_kartu(kartu):
    """Salin kartu dengan mempertahankan tipe list atau tuple."""
    if isinstance(kartu, list):
        return [kartu[0], kartu[1]]
    return (kartu[0], kartu[1])


def info_kartu(kartu):
    """Kembalikan nama file PNG (min_max.png) dan status balak (a == b) untuk kartu."""
    a, b = kartu[0], kartu[1]
    return InfoKartu(f"{min(a, b)}_{max(a, b)}.png", a == b)


def putar_kartu(kartu):
    """Balik posisi angka kartu sambil mempertahankan tipe list atau tuple."""
    if isinstance(kartu, list):
        return [kartu[1], kartu[0]]
    return (kartu[1], kartu[0])


def pasang_pertama(game, kartu):
    """Pasang kartu pertama ke papan yang masih kosong."""
    kartu_papan = _salin_kartu(kartu)
    game["papan"].append(kartu_papan)
    game["kiri"] = kartu_papan[0]
    game["kanan"] = kartu_papan[1]


def pasang_kiri(game, kartu):
    """Pasang kartu di ujung kiri papan."""
    if kartu[1] != game["kiri"]:
        kartu = putar_kartu(kartu)
    else:
        kartu = _salin_kartu(kartu)
    game["papan"].insert(0, kartu)
    game["kiri"] = kartu[0]


def pasang_kanan(game, kartu):
    """Pasang kartu di ujung kanan papan."""
    if kartu[0] != game["kanan"]:
        kartu = putar_kartu(kartu)
    else:
        kartu = _salin_kartu(kartu)
    game["papan"].append(kartu)
    game["kanan"] = kartu[1]


def pasang_kartu(game, kartu, sisi):
    """Pasang kartu ke papan sesuai sisi ('l' untuk kiri, selain itu kanan)."""
    if game["kiri"] is None:
        pasang_pertama(game, kartu)
    elif sisi == "l":
        pasang_kiri(game, kartu)
    else:
        pasang_kanan(game, kartu)