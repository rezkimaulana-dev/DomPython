from django.shortcuts import render

def meja(request):
    return render(request, "game/meja.html",{"game":{"Pemain":["player","CPU1","CPU2","CPU3"]}})