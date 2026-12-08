from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),

    path(
        "produtos/novo/",
        views.produto_novo,
        name="produto_novo"
    ),

    path(
        "movimentacoes/nova/",
        views.movimentacao_nova,
        name="movimentacao_nova"
    ),

    path(
        "estoque/",
        views.consultar_estoque,
        name="consultar_estoque"
    ),
]