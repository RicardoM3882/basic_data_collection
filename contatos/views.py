# contatos/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import render, redirect
from .forms import ContatoForm
from .models import Contato # Vamos usar mais tarde


def criar_contato(request):
    if request.method == 'POST':
        form = ContatoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_contatos') # Redireciona após salvar
    else:
        form = ContatoForm()
    
    return render(request, 'contatos/form_contato.html', {'form': form})

# contatos/views.py

# ... (imports existentes)


def listar_contatos(request):
    contatos = Contato.objects.all().order_by('nome')
    return render(request, 'contatos/lista_contatos.html', {'contatos': contatos})

def atualizar_contato(request, pk):
    contato = get_object_or_404(Contato, pk=pk)
    if request.method == 'POST':
        form = ContatoForm(request.POST, instance=contato)
        if form.is_valid():
            form.save()
            return redirect('listar_contatos')
    else:
        form = ContatoForm(instance=contato)
    
    return render(request, 'contatos/form_contato.html', {'form': form})

def deletar_contato(request, pk):
    contato = get_object_or_404(Contato, pk=pk)
    if request.method == 'POST':
        contato.delete()
        return redirect('listar_contatos')
    
    return render(request, 'contatos/confirmar_delete.html', {'contato': contato})