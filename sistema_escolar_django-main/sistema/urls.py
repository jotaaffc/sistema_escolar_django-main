from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cadastro/', include('portal.urls')),  # ERRO 4: sintaxe inválida. Deve ser: include('portal.urls') ou views.cadastro. CORREÇÃO: foi adicionado o include('portal.urls') para corrigir o erro 4, que estava apontando que a view 'cadastro' não existia em views.py.
]


# Verbos HTTP - FRONTEND <-> BACKEND
#  GET -> www.escola.com -> Exiba a página home da escola.
#  POST -> www.escola.com/cadastro -> Cadastrando um novo usuário.
#  PUT -> www.escola.com/logado/alterar/1 -> Alterando o dado do usuário.
#  DELETE -> www.escola.com/logado/deletar/1 -> Deletando um usuário.
