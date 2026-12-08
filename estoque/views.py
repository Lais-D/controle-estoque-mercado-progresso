
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import F
from django.shortcuts import render, redirect

from .models import Produto, Movimentacao
from .forms import ProdutoForm, MovimentacaoForm


@login_required
def inicio(request):
    produtos = Produto.objects.all()

    contexto = {
        "total_produtos": produtos.count(),
        "total_movimentacoes": Movimentacao.objects.count(),
        "estoque_baixo": produtos.filter(
            quantidade__lte=F("estoque_minimo")
        ).count(),
        "ultimos_produtos": produtos[:5],
    }

    return render(request, "estoque/inicio.html", contexto)


@login_required
def produto_novo(request):
    if request.method == "POST":
        form = ProdutoForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Produto cadastrado com sucesso!")
            return redirect("consultar_estoque")
    else:
        form = ProdutoForm()

    return render(
        request,
        "estoque/produto_form.html",
        {"form": form}
    )


@login_required
def movimentacao_nova(request):
    if request.method == "POST":
        form = MovimentacaoForm(request.POST)

        if form.is_valid():
            movimentacao = form.save(commit=False)
            produto = movimentacao.produto

            if (
                movimentacao.tipo == "saida"
                and movimentacao.quantidade > produto.quantidade
            ):
                form.add_error(
                    "quantidade",
                    "A saída não pode ser maior que o estoque disponível."
                )
            else:
                with transaction.atomic():
                    movimentacao.save()

                    if movimentacao.tipo == "entrada":
                        produto.quantidade += movimentacao.quantidade
                    else:
                        produto.quantidade -= movimentacao.quantidade

                    produto.save(update_fields=["quantidade"])

                messages.success(
                    request,
                    "Movimentação registrada com sucesso!"
                )
                return redirect("consultar_estoque")
    else:
        form = MovimentacaoForm()

    return render(
        request,
        "estoque/movimentacao_form.html",
        {"form": form}
    )


@login_required
def consultar_estoque(request):
    produtos = Produto.objects.all()

    pesquisa = request.GET.get("q", "").strip()

    if pesquisa:
        produtos = produtos.filter(nome__icontains=pesquisa)

    contexto = {
        "produtos": produtos,
        "pesquisa": pesquisa,
        "estoque_baixo": Produto.objects.filter(
            quantidade__lte=F("estoque_minimo")
        ).count(),
    }

    return render(
        request,
        "estoque/estoque_lista.html",
        contexto
    )
