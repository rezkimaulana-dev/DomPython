# Nama Project

DomPython: Game Domino Gaple berbasis CLI

## Tanggal Mulai

27 Oktober 2026

# Tugas Mata Kuliah

Pemrograman Berorientasi Objek (PBO)

# Nama Dosen

Wanvy Arifha Saputra, M.Kom. (Dosen Pengampu)

# Deskripsi

DomPython adalah game domino gaple berbasis Command Line Interface (CLI) yang dibuat dengan bahasa pemrograman Python. Pemain bermain di terminal melawan dua CPU, mulai dari pembagian kartu, pemasangan kartu di papan, sampai penentuan pemenang berdasarkan poin sisa kartu terkecil.

Project ini dibuat sebagai Tugas UTS mata kuliah Pemrograman Berorientasi Objek, Politeknik Negeri Banjarmasin.

# Anggota

| Nama                              | NIM         | Posisi     | URL Profile                                                                  |
| --------------------------------- | ----------- | ---------- | ---------------------------------------------------------------------------- |
| Rezki Maulana                     | C030325098  | developer  | [https://github.com/rezkimaulana-dev](https://github.com/rezkimaulana-dev)   |
| Miftakul Huda Septian Eka Saputra | C030325070  | developer  | https://github.com/LonelyNully                                                                            |
| Yuda Pangestu                     | C030325106  | developer  | https://github.com/yuudaDo                                                                            |
| Muhammad Abdillah                 | C030325144  | developer  | [https://github.com/abiingmuhammad](https://github.com/abiingmuhammad)       |
| Afid Maulana Triando              | C030325003  | developer  | [https://github.com/maulanatriandoafid-hash](https://github.com/maulanatriandoafid-hash) |
| Akhmad Rizal                      | C030325062  | developer  | [https://github.com/akhmadrizal982-cmyk](https://github.com/akhmadrizal982-cmyk) |

# Fitur

- Dek standar 28 kartu domino (0 sampai 6), diacak dan dibagi 7 kartu untuk tiap pemain
- 3 pemain: Player (manusia), CPU1, dan CPU2
- Pemasangan kartu otomatis diputar agar angkanya cocok dengan ujung kiri atau kanan papan
- Giliran dilewati (PASS) otomatis jika tidak ada kartu yang cocok
- Dua strategi bot: CPU1 memilih kartu terbesar, CPU2 memilih secara acak
- Permainan berakhir saat ada pemain yang kartunya habis atau semua pemain buntu (game blocked)
- Pemenang adalah pemain dengan poin sisa kartu terkecil

# Cara Menjalankan

Kebutuhan: Python 3.6 atau lebih baru. Tidak ada library tambahan.

```bash
git clone https://github.com/rezkimaulana-dev/DomPython.git
cd DomPython
python main.py
```

Saat giliran Player, ketik nomor indeks kartu yang ingin dipasang. Ketik `q` untuk keluar.

# Struktur Folder

```
DomPython/
├── main.py              # alur utama permainan dan input pemain
└── modules/
    ├── aturan.py        # dek, aturan jalan, giliran, poin, pemenang
    ├── pasang.py        # memutar dan memasang kartu di papan
    ├── bot.py           # strategi CPU1 dan CPU2
    └── tampilan.py      # gambar kartu, papan, header, dan hasil di terminal
```

# Pengembangan dengan AI

Sesuai arahan dosen pengampu, penggunaan alat bantu AI dalam project ini dicantumkan di sini:


- **Claude** (Anthropic): digunakan sebagai asisten untuk perancangan struktur, penjelasan konsep, peninjauan kode, serta pembuatan dokumentasi (README, flowchart, dan slide presentasi).
