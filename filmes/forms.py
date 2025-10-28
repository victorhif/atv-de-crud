from django import forms
from .models import Filme

class FilmeForm(forms.ModelForm):
    class Meta:
        model = Filme
        fields = ['titulo', 'diretor', 'ano_lancamento', 'genero', 'duracao', 'sinopse']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite o título do filme'}),
            'diretor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome do diretor'}),
            'ano_lancamento': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ano de lançamento'}),
            'genero': forms.Select(attrs={'class': 'form-control'}),
            'duracao': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Duração em minutos'}),
            'sinopse': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Sinopse do filme'}),
        }
        labels = {
            'titulo': 'Título do Filme',
            'diretor': 'Nome do Diretor',
            'ano_lancamento': 'Ano de Lançamento',
            'genero': 'Gênero',
            'duracao': 'Duração (minutos)',
            'sinopse': 'Sinopse',
        }