from django.db import models
from django.urls import reverse

class Filme(models.Model):
    GENEROS = [
        ('ACAO', 'Ação'),
        ('AVENTURA', 'Aventura'),
        ('COMEDIA', 'Comédia'),
        ('DRAMA', 'Drama'),
        ('FICCAO', 'Ficção Científica'),
        ('TERROR', 'Terror'),
        ('ROMANCE', 'Romance'),
        ('ANIMACAO', 'Animação'),
    ]
    

    titulo = models.CharField(max_length=200, verbose_name='Título')
    diretor = models.CharField(max_length=100, verbose_name='Diretor')
    ano_lancamento = models.IntegerField(verbose_name='Ano de Lançamento')
    genero = models.CharField(max_length=20, choices=GENEROS, verbose_name='Gênero')
    duracao = models.IntegerField(verbose_name='Duração (minutos)')
    sinopse = models.TextField(verbose_name='Sinopse', blank=True)
    

    data_cadastro = models.DateTimeField(auto_now_add=True, verbose_name='Data de Cadastro')

    class Meta:
        verbose_name = 'Filme'
        verbose_name_plural = 'Filmes'
        ordering = ['-data_cadastro']  # Ordena do mais recente para o mais antigo

    def __str__(self):
        return f"{self.titulo} ({self.ano_lancamento})"

    def get_absolute_url(self):
        return reverse('filme_detalhe', kwargs={'pk': self.pk})