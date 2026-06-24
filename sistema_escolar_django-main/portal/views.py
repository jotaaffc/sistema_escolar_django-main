from django.shortcuts import render

# GET, POST, PUT, DELETE
# REQUEST <-> RESPONSE
# RENDER -> RENDERIZAR

# CRIANDO UMA VIEW PARA APRESENTAR A PÁGINA INDEX - USE FUNÇÃO
def index(request):  # É a request feita pelo usuário
    return render(
        request,
        'portal/index.html'  # ERRO 2: caminho errado. Deve ser 'portal/index.html'. CORREÇÃO: foi alterado para 'portal/index.html' para corrigir o erro 2, que estava apontando que o caminho do template estava errado.
    )

def cadastro(request):
    return render(
        request, 
        'portal/cadastro.html') # CORREÇÃO: foi criada a função cadastro() para corrigir o erro 8, que estava apontando que a view 'cadastro' não existia em views.py.
