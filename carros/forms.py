from django import forms
from .models import Carro
class CarroForm(forms.ModelForm):
    class Meta:
        model = Carro
        fields = ['marca', 'modelo','ano', 'placa', 'valor_diaria']
        # widgets = {'data_retirada': forms.DateInput(attrs={'type': 'date'}), 'data_devolucao': forms.DateInput(attrs={'type': 'date'}),}