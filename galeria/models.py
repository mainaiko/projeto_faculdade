from django.db import models
from django.urls import reverse


class Categoria(models.Model):
    nome = models.CharField("nome", max_length=100)
    slug = models.SlugField(
        "endereço (slug)",
        unique=True,
        help_text="Preenchido automaticamente a partir do nome. Usado no filtro da galeria.",
    )

    class Meta:
        verbose_name = "categoria"
        verbose_name_plural = "categorias"
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Obra(models.Model):
    titulo = models.CharField("título", max_length=200)
    imagem = models.ImageField("imagem", upload_to="obras/")
    descricao = models.TextField("descrição", blank=True)
    data_criacao = models.DateField("data de criação")
    categoria = models.ForeignKey(
        Categoria,
        verbose_name="categoria",
        on_delete=models.PROTECT,
        related_name="obras",
    )
    criado_em = models.DateTimeField("cadastrado em", auto_now_add=True)

    class Meta:
        verbose_name = "obra"
        verbose_name_plural = "obras"
        ordering = ["-data_criacao", "-criado_em"]

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse("galeria:detalhe", args=[self.pk])
