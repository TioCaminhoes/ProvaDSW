from django import forms

from .models import Integrante, Projeto
from django.forms import inlineformset_factory

class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ['titulo', 'resumo', 'area', 'orientador', 'coorientador' , 'banners']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'resumo': forms.Textarea(attrs={'class': 'form-control'}),
            'area': forms.Select(attrs={'class': 'form-control'}),
            'orientador': forms.TextInput(attrs={'class': 'form-control'}),
            'coorientador': forms.TextInput(attrs={'class': 'form-control'}),
            'banners': forms.FileInput(attrs={'class': 'form-control'}),
        }

    def clean_titulo(self):
        titulo = self.cleaned_data.get('titulo')
        if titulo.isupper():
            raise forms.ValidationError("Não pode estar tudo maiusculo")
        return titulo


IntegranteFormSet = inlineformset_factory(
    Projeto,
    Integrante,
    fields=['nome', 'matricula'],
    extra=2,
    can_delete=True,
    widgets={
        'nome': forms.TextInput(attrs={'class': 'form-control'}),
        'matricula': forms.TextInput(attrs={'class': 'form-control'}),
    }
)
    
        