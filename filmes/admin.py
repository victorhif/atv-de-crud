from django.contrib import admin
from .models import Filme

@admin.register(Filme)
class FilmeAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'diretor', 'ano_lancamento', 'genero', 'duracao', 'data_cadastro']
    list_filter = ['genero', 'ano_lancamento', 'data_cadastro']
    search_fields = ['titulo', 'diretor', 'sinopse']
    ordering = ['-data_cadastro']