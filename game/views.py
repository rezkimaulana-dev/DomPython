from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_POST

from .logic import aturan
from .logic.engine import (
    jalankan_giliran_cpu,
    proses_main_kartu,
    proses_pass,
    siapkan_context,
)

SESSION_KEY = "domino_game"
PILIH_SISI_SESSION_KEY = "domino_pilih_sisi_indeks"
PESERTA = ["Player", "CPU1", "CPU2", "CPU3"]


def _buat_game():
    """Inisialisasi state permainan domino baru untuk 4 pemain."""
    dek = aturan.buat_dek([])
    return {
        "papan": [],
        "kiri": None,
        "kanan": None,
        "tangan": aturan.bagi_kartu(PESERTA, dek, {}),
        "giliran": "Player",
        "riwayat": [],
        "pesan": "",
    }


@require_GET
def meja(request):
    """Tampilkan halaman meja permainan domino dari state session."""
    if SESSION_KEY not in request.session:
        request.session[SESSION_KEY] = _buat_game()

    game = request.session[SESSION_KEY]
    pilih_sisi_indeks = request.session.pop(
        PILIH_SISI_SESSION_KEY,
        request.GET.get("pilih_sisi"),
    )
    context = siapkan_context(game, PESERTA, pilih_sisi_indeks=pilih_sisi_indeks)
    return render(request, "game/meja.html", context)


@require_POST
def game_baru(request):
    """Reset state game di session lalu arahkan kembali ke halaman meja."""
    request.session.pop(PILIH_SISI_SESSION_KEY, None)
    request.session[SESSION_KEY] = _buat_game()
    return redirect("meja")


@require_POST
def main_kartu(request):
    """Proses langkah pemain berdasarkan indeks serta sisi, lalu jalankan giliran CPU."""
    game = request.session.get(SESSION_KEY)
    if game is None:
        return redirect("meja")

    indeks = request.POST.get("indeks")
    sisi = request.POST.get("sisi")

    status = proses_main_kartu(game, indeks, sisi)
    if status == "selesai":
        request.session.pop(PILIH_SISI_SESSION_KEY, None)
        jalankan_giliran_cpu(game, PESERTA)
    elif status == "pilih_sisi":
        request.session[PILIH_SISI_SESSION_KEY] = int(indeks)
    else:
        request.session.pop(PILIH_SISI_SESSION_KEY, None)

    request.session[SESSION_KEY] = game
    request.session.modified = True
    return redirect("meja")


@require_POST
def pass_giliran(request):
    """Proses giliran pass pemain lalu jalankan giliran CPU."""
    game = request.session.get(SESSION_KEY)
    if game is None:
        return redirect("meja")

    request.session.pop(PILIH_SISI_SESSION_KEY, None)
    status = proses_pass(game)
    if status == "selesai":
        jalankan_giliran_cpu(game, PESERTA)

    request.session[SESSION_KEY] = game
    request.session.modified = True
    return redirect("meja")
