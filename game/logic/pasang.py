
def putar_kartu(kartu):
    return(kartu[1], kartu[0])

 
def pasang_pertama(game, kartu):
    game["papan"].append(kartu)
    game["kiri"] = kartu[0]
    game["kanan"] = kartu[1]

 
def pasang_kiri(game, kartu):
    if kartu[1] != game["kiri"]:
        kartu = putar_kartu(kartu)
    game["papan"].insert(0, kartu)
    game["kiri"] = kartu[0]

 
def pasang_kanan(game, kartu):
    if kartu[0] != game["kanan"]:
        kartu = putar_kartu(kartu)
    game["papan"].append(kartu)
    game["kanan"] = kartu[1]

 
def pasang_kartu(game, kartu, sisi):
    if game["kiri"] is None:
        pasang_pertama(game, kartu)
    elif sisi == "l":
        pasang_kiri(game, kartu)
    else:
        pasang_kanan(game, kartu)