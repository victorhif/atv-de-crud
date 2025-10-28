from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from .models import Filme
from .forms import FilmeForm

# ListView - Listar todos os filmes
class FilmeListView(ListView):
    model = Filme
    template_name = 'filmes/listar.html'
    context_object_name = 'filmes'
    paginate_by = 8
    ordering = ['-data_cadastro']

# DetailView - Ver detalhes de um filme
class FilmeDetailView(DetailView):
    model = Filme
    template_name = 'filmes/detalhe.html'
    context_object_name = 'filme'

# CreateView - Adicionar novo filme
class FilmeCreateView(SuccessMessageMixin, CreateView):
    model = Filme
    form_class = FilmeForm
    template_name = 'filmes/form.html'
    success_url = reverse_lazy('filme_lista')
    success_message = "Filme '%(titulo)s' cadastrado com sucesso!"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = 'Adicionar Novo Filme'
        context['texto_botao'] = 'Cadastrar Filme'
        return context

# UpdateView - Editar filme existente
class FilmeUpdateView(SuccessMessageMixin, UpdateView):
    model = Filme
    form_class = FilmeForm
    template_name = 'filmes/form.html'
    success_url = reverse_lazy('filme_lista')
    success_message = "Filme '%(titulo)s' atualizado com sucesso!"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = f'Editar {self.object.titulo}'
        context['texto_botao'] = 'Atualizar Filme'
        return context

# DeleteView - Excluir filme
class FilmeDeleteView(SuccessMessageMixin, DeleteView):
    model = Filme
    template_name = 'filmes/confirm_delete.html'
    success_url = reverse_lazy('filme_lista')
    context_object_name = 'filme'
    success_message = "Filme excluído com sucesso!"