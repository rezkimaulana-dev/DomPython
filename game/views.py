import random
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_POST
from . import aturan

SESSION_KEY = "domino_game"
PEMAIN = ("Player", "CPU1", "CPU2", "CPU3")


def init_game(request):
    dek = [[i, j] for i in range(7) for j in range(i, 7)]
    random.shuffle(dek)
    state = {
        "pemain": list(PEMAIN),
        "tangan": {p: dek[i * 7 : (i + 1) * 7] for i, p in enumerate(PEMAIN)},
        "papan": [],
        "ujung_kiri": None,
        "ujung_kanan": None,
        "giliran": "Player",
        "riwayat": ["Permainan baru dimulai."],
        "selesai": False,
        "poin": {},
        "pemenang": None,
    }
    request.session[SESSION_KEY] = state
    request.session.modified = True
    return state


def get_game(request):
    state = request.session.get(SESSION_KEY)
    return state if isinstance(state, dict) and "tangan" in state else init_game(request)


@require_GET
def meja(request):
    state = get_game(request)
    papan, tangan = state["papan"], state["tangan"]
    kiri = papan[0][0] if papan else state["ujung_kiri"]
    kanan = papan[-1][1] if papan else state["ujung_kanan"]
    state["ujung_kiri"], state["ujung_kanan"] = kiri, kanan

    if state["selesai"] or aturan.cek_tangan_kosong(tangan) or (papan and aturan.semua_buntu(tangan, kiri, kanan)):
        state["selesai"] = True
        state["poin"] = {p: aturan.hitung_poin(k) for p, k in tangan.items()}
        state["pemenang"] = aturan.tentukan_pemenang(state["poin"])
        request.session.modified = True

    tangan_player = tangan["Player"]
    kartu_valid = []
    if not state["selesai"] and aturan.bisa_jalan(tangan_player, kiri, kanan):
        kartu_valid = [k for k in tangan_player if aturan.cek_kartu(k, kiri, kanan)]

    return render(request, "game/meja.html", {
        "game": {**state, "Pemain": state["pemain"]},
        "papan": papan,
        "ujung_kiri": kiri,
        "ujung_kanan": kanan,
        "tangan_player": tangan_player,
        "kartu_valid": kartu_valid,
        "jumlah_kartu_cpu": {cpu: len(tangan[cpu]) for cpu in PEMAIN[1:]},
        "giliran": state["giliran"],
        "riwayat": state["riwayat"],
        "selesai": state["selesai"],
        "poin": state["poin"],
        "pemenang": state["pemenang"],
    })


@require_POST
def game_baru(request):
    init_game(request)
    return redirect("meja")