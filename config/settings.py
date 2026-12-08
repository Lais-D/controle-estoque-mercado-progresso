
"""
Configurações do projeto Mercado Progresso.
"""

import os
from pathlib import Path
from django.core.management.utils import get_random_secret_key

BASE_DIR = Path(__file__).resolve().parent.parent


# SEGURANÇA
# Utilize uma variável de ambiente para a chave secreta.
# A chave aleatória abaixo é apenas uma alternativa para desenvolvimento.

SECRET_KEY = (
    os.environ.get("DJANGO_SECRET_KEY")
    or get_random_secret_key()
)

DEBUG = os.environ.get("DJANGO_DEBUG", "True").lower() == "true"

ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
    "fantastic-lamp-q7g4ggqxv5pxc4wvj-8000.app.github.dev",
]


# APLICATIVOS INSTALADOS

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "estoque",
]


# MIDDLEWARE

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


ROOT_URLCONF = "config.urls"


# CONFIGURAÇÃO DOS MODELOS HTML

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


WSGI_APPLICATION = "config.wsgi.application"


# BANCO DE DADOS SQLITE

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# VALIDAÇÃO DE SENHAS

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# IDIOMA E HORÁRIO

LANGUAGE_CODE = "pt-br"

TIME_ZONE = "America/Sao_Paulo"

USE_I18N = True

USE_TZ = True


# ARQUIVOS ESTÁTICOS

STATIC_URL = "/static/"


# TIPO PADRÃO DE IDENTIFICADOR

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# PROTEÇÃO CSRF PARA O GITHUB CODESPACES

CSRF_TRUSTED_ORIGINS = [
    "https://localhost:8000",
    "https://fantastic-lamp-q7g4ggqxv5pxc4wvj-8000.app.github.dev",
]


# REDIRECIONAMENTO DE LOGIN E LOGOUT

LOGIN_URL = "/accounts/login/"

LOGIN_REDIRECT_URL = "/"

LOGOUT_REDIRECT_URL = "/accounts/login/"
