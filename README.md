# 🎬 Catálogo de Filmes

Sistema web completo desenvolvido em Django utilizando Class-Based Views (CBV) para gerenciamento de um catálogo de filmes.

## 📋 Descrição do Projeto

Este projeto implementa um CRUD completo (Create, Read, Update, Delete) para gerenciar um catálogo de filmes, utilizando as seguintes Class-Based Views do Django:

- **ListView** - Listagem de filmes
- **DetailView** - Detalhes de um filme específico
- **CreateView** - Adicionar novo filme
- **UpdateView** - Editar filme existente
- **DeleteView** - Excluir filme

## 🚀 Tecnologias Utilizadas

- Python 3.x
- Django 4.2.7
- Bootstrap 5
- SQLite (banco de dados)

## 📁 Estrutura do Projeto
| Rota | View | Descrição | Template |
|------|------|-----------|----------|
| `/` | `FilmeListView` | Lista todos os filmes | `listar.html` |
| `/filme/<int:pk>/` | `FilmeDetailView` | Detalhes de um filme | `detalhe.html` |
| `/filme/novo/` | `FilmeCreateView` | Adicionar novo filme | `form.html` |
| `/filme/<int:pk>/editar/` | `FilmeUpdateView` | Editar filme existente | `form.html` |
| `/filme/<int:pk>/deletar/` | `FilmeDeleteView` | Excluir filme | `confirm_delete.html` |

## Prints das telas
<img width="1599" height="633" alt="Captura de tela 2025-11-02 154151" src="https://github.com/user-attachments/assets/0efdbb5b-df9b-471e-805f-14c1f69efbc1" />
<img width="1599" height="759" alt="Captura de tela 2025-11-02 154206" src="https://github.com/user-attachments/assets/2dfc563f-36c5-4471-8a64-061afb18378c" />
<img width="1599" height="669" alt="Captura de tela 2025-11-02 154226" src="https://github.com/user-attachments/assets/0839a7c2-753c-476f-967e-98c3534c4082" />
<img width="1599" height="564" alt="Captura de tela 2025-11-02 154240" src="https://github.com/user-attachments/assets/604aca8d-9f91-4064-b41c-85d92d03310f" />

## 🎯 Modelo de Dados

O model `Filme` contém os seguintes campos:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `titulo` | CharField(200) | Título do filme |
| `diretor` | CharField(100) | Nome do diretor |
| `ano_lancamento` | IntegerField | Ano de lançamento |
| `genero` | CharField(20) | Gênero do filme (choices) |
| `duracao` | IntegerField | Duração em minutos |
| `sinopse` | TextField | Sinopse do filme |
| `data_cadastro` | DateTimeField | Data de cadastro (automático) |

## 🛠️ Instalação e Configuração

### 1. Clonar o repositório
```bash
git clone <url-do-repositorio>
cd meu_projeto_filmes
