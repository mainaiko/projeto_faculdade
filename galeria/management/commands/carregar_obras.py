"""Cadastra as obras iniciais a partir das imagens em dados_iniciais/obras/.

Uso:  python manage.py carregar_obras
Pode ser executado mais de uma vez: obras já cadastradas (mesmo título) são ignoradas.
"""

from datetime import date
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from galeria.models import Categoria, Obra

PASTA_IMAGENS = Path(settings.BASE_DIR) / "dados_iniciais" / "obras"

OBRAS = [
    {
        "titulo": "Abóbora Sinistra",
        "arquivo": "abobora-sinistra.jpg",
        "categoria": "Pixel Art",
        "data_criacao": date(2025, 10, 31),
        "descricao": "Abóbora de Halloween em pixel art, com sorriso malicioso e textura "
        "construída pixel a pixel em tons quentes.",
    },
    {
        "titulo": "Estudos de Mago",
        "arquivo": "estudos-de-mago.jpg",
        "categoria": "Estudos",
        "data_criacao": date(2025, 6, 15),
        "descricao": "Dois estudos de personagem de um velho mago de chapéu azul: "
        "um fumando cachimbo e outro com olhos brilhantes.",
    },
    {
        "titulo": "Gwen Encapuzada",
        "arquivo": "gwen-encapuzada.jpg",
        "categoria": "Fan Art",
        "data_criacao": date(2025, 3, 10),
        "descricao": "Fan art da Spider-Gwen em pintura digital, com pinceladas expressivas "
        "em ciano e magenta sobre fundo escuro.",
    },
    {
        "titulo": "Cavaleiro de Aço",
        "arquivo": "cavaleiro-de-aco.jpg",
        "categoria": "Pintura Digital",
        "data_criacao": date(2025, 8, 2),
        "descricao": "Retrato de um cavaleiro com elmo desgastado pela batalha, iluminado "
        "por brasas em meio à escuridão.",
    },
    {
        "titulo": "Floresta Encantada",
        "arquivo": "floresta-encantada.jpg",
        "categoria": "Paisagem",
        "data_criacao": date(2025, 5, 20),
        "descricao": "Paisagem fantástica de uma trilha na floresta sob céu rosado, com uma "
        "serpente gigante ao fundo e um vaga-lume luminoso em primeiro plano.",
    },
    {
        "titulo": "Rainha de Olhos Brancos",
        "arquivo": "rainha-de-olhos-brancos.jpg",
        "categoria": "Retrato",
        "data_criacao": date(2025, 11, 5),
        "descricao": "Retrato em escala de cinza de uma rainha de olhar luminoso, "
        "com tiara delicada e manto escuro.",
    },
]


class Command(BaseCommand):
    help = "Cadastra as obras iniciais do portfólio (dados_iniciais/obras/)."

    def handle(self, *args, **options):
        criadas = 0
        for dados in OBRAS:
            if Obra.objects.filter(titulo=dados["titulo"]).exists():
                self.stdout.write(f"- Já existe: {dados['titulo']}")
                continue

            categoria, _ = Categoria.objects.get_or_create(
                slug=slugify(dados["categoria"]),
                defaults={"nome": dados["categoria"]},
            )
            obra = Obra(
                titulo=dados["titulo"],
                descricao=dados["descricao"],
                data_criacao=dados["data_criacao"],
                categoria=categoria,
            )
            with open(PASTA_IMAGENS / dados["arquivo"], "rb") as arquivo:
                obra.imagem.save(dados["arquivo"], File(arquivo), save=True)

            criadas += 1
            self.stdout.write(self.style.SUCCESS(f"+ Cadastrada: {obra.titulo}"))

        self.stdout.write(self.style.SUCCESS(f"Concluído: {criadas} obra(s) nova(s)."))
