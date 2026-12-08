from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone


class Produto(models.Model):
    nome = models.CharField(max_length=120)
    quantidade = models.PositiveIntegerField(default=0)
    validade = models.DateField(null=True, blank=True)
    estoque_minimo = models.PositiveIntegerField(default=5)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Movimentacao(models.Model):

    TIPOS = [
        ("entrada", "Entrada"),
        ("saida", "Saída"),
    ]

    produto = models.ForeignKey(
        Produto,
        on_delete=models.PROTECT,
        related_name="movimentacoes"
    )

    tipo = models.CharField(max_length=10, choices=TIPOS)

    quantidade = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    data = models.DateField(default=timezone.localdate)

    observacao = models.CharField(
        max_length=200,
        blank=True
    )

    class Meta:
        ordering = ["-data", "-id"]

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.produto.nome}"