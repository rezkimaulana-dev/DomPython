from random import shuffle

def buat_dek(dek):
    for angka_kiri in range(7):
        for angka_kanan in range (angka_kiri, 7):
            dek.append((angka_kanan, angka_kiri))
    return dek

def acak_dek(dek):
    shuffle(dek)
    return dek