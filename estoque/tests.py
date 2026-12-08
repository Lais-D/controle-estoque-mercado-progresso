
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Produto, Movimentacao


class TestesControleEstoque(TestCase):

    def setUp(self):
        Usuario = get_user_model()

        self.usuario = Usuario.objects.create_user(
            username="teste_estoque",
            password="SenhaTeste123!"
        )

        self.client.force_login(self.usuario)

        self.produto = Produto.objects.create(
            nome="Arroz 5 kg",
            quantidade=20,
            validade="2027-05-10",
            estoque_minimo=5
        )

    def test_cadastrar_produto(self):
        resposta = self.client.post(
            reverse("produto_novo"),
            {
                "nome": "Feijão 1 kg",
                "quantidade": 3,
                "validade": "2027-04-15",
                "estoque_minimo": 5
            }
        )

        self.assertEqual(resposta.status_code, 302)
        self.assertTrue(
            Produto.objects.filter(nome="Feijão 1 kg").exists()
        )

    def test_registrar_entrada(self):
        resposta = self.client.post(
            reverse("movimentacao_nova"),
            {
                "produto": self.produto.pk,
                "tipo": "entrada",
                "quantidade": 5,
                "data": "2026-12-07",
                "observacao": "Reposição"
            }
        )

        self.assertEqual(resposta.status_code, 302)

        self.produto.refresh_from_db()

        self.assertEqual(self.produto.quantidade, 25)
        self.assertEqual(Movimentacao.objects.count(), 1)

    def test_registrar_saida(self):
        resposta = self.client.post(
            reverse("movimentacao_nova"),
            {
                "produto": self.produto.pk,
                "tipo": "saida",
                "quantidade": 2,
                "data": "2026-12-07",
                "observacao": "Venda"
            }
        )

        self.assertEqual(resposta.status_code, 302)

        self.produto.refresh_from_db()

        self.assertEqual(self.produto.quantidade, 18)
        self.assertEqual(Movimentacao.objects.count(), 1)

    def test_impedir_saida_maior_que_estoque(self):
        resposta = self.client.post(
            reverse("movimentacao_nova"),
            {
                "produto": self.produto.pk,
                "tipo": "saida",
                "quantidade": 25,
                "data": "2026-12-07",
                "observacao": "Teste de limite"
            }
        )

        self.assertEqual(resposta.status_code, 200)

        self.produto.refresh_from_db()

        self.assertEqual(self.produto.quantidade, 20)
        self.assertEqual(Movimentacao.objects.count(), 0)

    def test_consultar_produtos_e_alertas(self):
        Produto.objects.create(
            nome="Feijão 1 kg",
            quantidade=3,
            estoque_minimo=5
        )

        resposta = self.client.get(
            reverse("consultar_estoque")
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Estoque baixo")
        self.assertEqual(resposta.context["estoque_baixo"], 1)

    def test_paginas_protegidas_exigem_login(self):
        self.client.logout()

        rotas_protegidas = [
            "inicio",
            "produto_novo",
            "movimentacao_nova",
            "consultar_estoque",
        ]

        for nome_rota in rotas_protegidas:
            with self.subTest(rota=nome_rota):
                resposta = self.client.get(reverse(nome_rota))

                self.assertEqual(resposta.status_code, 302)
                self.assertTrue(
                    resposta.url.startswith(reverse("login"))
                )
