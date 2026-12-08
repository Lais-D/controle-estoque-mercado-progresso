
# Mercado Progresso — Sistema de Controle de Estoque

## 1. Apresentação

O Mercado Progresso é um sistema de controle de estoque desenvolvido como MVP utilizando Python e Django.

O objetivo é facilitar o gerenciamento de produtos, controlar entradas e saídas de mercadorias e acompanhar os níveis de estoque, contribuindo para uma organização mais eficiente.

## 2. Funcionalidades

- Cadastro de produtos.
- Consulta de produtos e quantidades disponíveis.
- Registro de entrada de mercadorias.
- Registro de saída de mercadorias.
- Controle de data de validade.
- Definição de estoque mínimo.
- Alertas de estoque baixo.
- Autenticação de usuários.
- Painel administrativo para gerenciamento.

## 3. Tecnologias utilizadas

- Python 3.14
- Django 5.2.20
- SQLite
- HTML5
- CSS3
- Git e GitHub
- GitHub Actions

## 4. Instalação

Clone o repositório:

```bash
git clone https://github.com/Lais-D/controle-estoque-mercado-progresso.git
```

Entre na pasta:

```bash
cd controle-estoque-mercado-progresso
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Linux ou Codespaces:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Crie as tabelas do banco de dados:

```bash
python manage.py migrate
```

Crie um usuário administrador:

```bash
python manage.py createsuperuser
```

Inicie o servidor:

```bash
python manage.py runserver
```

Acesse pelo navegador:

http://127.0.0.1:8000/

## 5. Testes automatizados

Para executar os testes:

```bash
python manage.py test estoque
```

Os testes verificam o cadastro de produtos, movimentações, controle de quantidades e alertas de estoque.

## 6. Integração contínua

O projeto utiliza GitHub Actions para executar automaticamente:

- Verificação das configurações do Django.
- Instalação das dependências.
- Execução dos testes automatizados.

## 7. Banco de dados

O projeto utiliza SQLite para armazenar os produtos e as movimentações do estoque.

## 8. Repositório

GitHub:

https://github.com/Lais-D/controle-estoque-mercado-progresso

---

Projeto desenvolvido para o Mercado Progresso.
