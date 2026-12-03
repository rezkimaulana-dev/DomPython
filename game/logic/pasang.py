## TODO : memutar posisi kartu dari misal [1|2] => [2|1]
def putar_kartu(kartu):
    return(kartu[1], kartu[0])

## TODO : pasang kartu pertama ke papan (pasti kiri)
def pasang_pertama(game, kartu):
    game["papan"].append(kartu)
    game["kiri"] = kartu[0]
    game["kanan"] = kartu[1]

## TODO : pasang posisi kartu ke kiri ini indexnya (0) maka perbandingan pakai (1)
# jika isi dari unit kartu misal [2|1] dan bisa jalan adalah 2 dan 4, karena last kartu di kiri [2|3]
# maka kartu [2|1] harus di balik agar matching [1|2] [2|3] menggunakan fungsi putar_kartu()
# jika matching di awal pakai insert(posisi, data) untuk menambahkan kartu ke papan
def pasang_kiri(game, kartu):
    if kartu[1] != game["kiri"]:
        kartu = putar_kartu(kartu)
    game["papan"].insert(0, kartu)
    game["kiri"] = kartu[0]

# TODO : pasang posisi kartu ke kanan
# sama halnya seperti penjelasan fungsi pasang_kiri() namun ini versi kanannya
# tapi jika matching dari awal dia menggunakan append(data) artinya posisi terakhir
def pasang_kanan(game, kartu):
    if kartu[0] != game["kanan"]:
        kartu = putar_kartu(kartu)
    game["papan"].append(kartu)
    game["kanan"] = kartu[1]

# TODO : penentu akhir pasang kartu antara kiri atau kanan menggunakan keputusan sisi yang telah ditentukan
# jika kiri masih None maka pakai fungsi pasang_pertama(), jika kiri/kanan maka fungsi pasang_kiri() atau pasang_kanan()  
def pasang_kartu(game, kartu, sisi):
    if game["kiri"] is None:
        pasang_pertama(game, kartu)
    elif sisi == "l":
        pasang_kiri(game, kartu)
    else:
        pasang_kanan(game, kartu)