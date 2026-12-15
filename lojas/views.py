from django.shortcuts import render, redirect, get_object_or_404
from .models import Loja
from .forms import LojaForm


def inicio(request):
    lojas = Loja.objects.all()
    return render(request, 'lojas/inicio.html', {'lojas': lojas})


def detalhes(request, id):
    loja = get_object_or_404(Loja, id=id)
    return render(request, 'lojas/detalhes.html', {'loja': loja})


def cadastrar(request):
    if request.method == 'POST':
        form = LojaForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('inicio')
    else:
        form = LojaForm()

    return render(request, 'lojas/cadastrar.html', {'form': form})