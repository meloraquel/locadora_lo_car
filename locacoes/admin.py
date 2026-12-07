from django.contrib import admin
from .models import Locacao

# Register your models here.
@admin.register(Locacao)
class LocacaoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'carro','data_retirada', 'data_devolucao', 'valor_total', 'ativa')
    search_fields = ('cliente', 'carro','data_retirada', 'data_devolucao')
    list_filter = ('ativa',)
    list_editable = ('ativa',)

