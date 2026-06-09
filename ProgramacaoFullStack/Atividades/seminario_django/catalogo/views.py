from django.shortcuts import render
from .models import Jogo

def listar_jogos(request):
    jogos = Jogo.objects.all()
    return render(request, 'jogos.html', {'jogos': jogos})