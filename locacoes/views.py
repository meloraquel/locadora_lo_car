from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, ListView
from .models import Locacao


class LocacaoListView(ListView):
    model = Locacao
    template_name = 'locacoes/lista.html'
    context_object_name = 'locacoes'


class LocacaoCreateView(CreateView):
    model = Locacao
    fields = ['cliente', 'carro', 'data_retirada', 'data_devolucao']
    template_name = 'form.html'
    success_url = reverse_lazy('locacoes:lista')


@require_POST
def atualizar_devolucao(request, pk):
    locacao = get_object_or_404(Locacao, pk=pk)
    locacao.ativa = request.POST.get('devolvida') != '1'
    locacao.save()
    return redirect('locacoes:lista')