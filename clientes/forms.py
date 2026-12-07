from django import forms
from .models import Cliente
class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nome','cpf','telefone','email']
        # widgets = {'data_retirada': forms.DateInput(attrs={'type': 'date'}), 'data_devolucao': forms.DateInput(attrs={'type': 'date'}),}