from django.contrib import admin
from django.utils.html import format_html

from .models import Categoria, Obra


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nome", "slug", "total_obras")
    search_fields = ("nome",)
    prepopulated_fields = {"slug": ("nome",)}

    @admin.display(description="quantidade de obras")
    def total_obras(self, obj):
        return obj.obras.count()


@admin.register(Obra)
class ObraAdmin(admin.ModelAdmin):
    list_display = ("miniatura", "titulo", "categoria", "data_criacao", "criado_em")
    list_display_links = ("miniatura", "titulo")
    list_filter = ("categoria", "data_criacao")
    search_fields = ("titulo", "descricao", "categoria__nome")
    date_hierarchy = "data_criacao"
    list_select_related = ("categoria",)
    readonly_fields = ("pre_visualizacao", "criado_em")
    fields = (
        "titulo",
        "categoria",
        "imagem",
        "pre_visualizacao",
        "data_criacao",
        "descricao",
        "criado_em",
    )

    @admin.display(description="imagem")
    def miniatura(self, obj):
        if obj.imagem:
            return format_html(
                '<img src="{}" alt="{}" style="height:60px;width:60px;object-fit:cover;border:1px solid #ccc;">',
                obj.imagem.url,
                obj.titulo,
            )
        return "—"

    @admin.display(description="pré-visualização")
    def pre_visualizacao(self, obj):
        if obj.imagem:
            return format_html(
                '<img src="{}" alt="{}" style="max-height:300px;max-width:100%;">',
                obj.imagem.url,
                obj.titulo,
            )
        return "A pré-visualização aparecerá após salvar a obra."
