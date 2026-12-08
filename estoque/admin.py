from django.contrib import admin
from .models import Produto, Movimentacao


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = (
        "nome",
        "quantidade",
        "validade",
        "estoque_minimo",
    )

    search_fields = ("nome",)
    list_filter = ("validade",)


@admin.register(Movimentacao)
class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = (
        "produto",
        "tipo",
        "quantidade",
        "data",
    )

    search_fields = ("produto__nome",)
    list_filter = ("tipo", "data")


admin.site.site_header = "Mercado Progresso"
admin.site.site_title = "Controle de Estoque"
admin.site.index_title = "Gerenciamento do Estoque"