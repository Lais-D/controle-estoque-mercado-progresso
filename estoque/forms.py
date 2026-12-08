
from django import forms
from .models import Produto, Movimentacao


class ProdutoForm(forms.ModelForm):

    class Meta:
        model = Produto
        fields = [
            "nome",
            "quantidade",
            "validade",
            "estoque_minimo",
        ]

        labels = {
            "nome": "Nome do produto",
            "quantidade": "Quantidade disponível",
            "validade": "Data de validade",
            "estoque_minimo": "Estoque mínimo",
        }

        widgets = {
            "nome": forms.TextInput(attrs={
                "class": "campo",
                "placeholder": "Ex.: Arroz 5 kg"
            }),
            "quantidade": forms.NumberInput(attrs={
                "class": "campo",
                "min": "0"
            }),
            "validade": forms.DateInput(attrs={
                "class": "campo",
                "type": "date"
            }),
            "estoque_minimo": forms.NumberInput(attrs={
                "class": "campo",
                "min": "0"
            }),
        }


class MovimentacaoForm(forms.ModelForm):

    class Meta:
        model = Movimentacao
        fields = [
            "produto",
            "tipo",
            "quantidade",
            "data",
            "observacao",
        ]
