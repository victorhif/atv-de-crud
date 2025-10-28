from django.urls import path
from .views import (
    FilmeListView,
    FilmeDetailView,
    FilmeCreateView,
    FilmeUpdateView,
    FilmeDeleteView
)

urlpatterns = [
    # Lista todos os filmes
    path('', FilmeListView.as_view(), name='filme_lista'),
    
    # Detalhes de um filme específico
    path('filme/<int:pk>/', FilmeDetailView.as_view(), name='filme_detalhe'),
    
    # Criar novo filme
    path('filme/novo/', FilmeCreateView.as_view(), name='filme_novo'),
    
    # Editar filme existente
    path('filme/<int:pk>/editar/', FilmeUpdateView.as_view(), name='filme_editar'),
    
    # Excluir filme
    path('filme/<int:pk>/deletar/', FilmeDeleteView.as_view(), name='filme_deletar'),
]