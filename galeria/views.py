from django.shortcuts import get_object_or_404, render

from .models import Categoria, Obra


def galeria(request):
    """Página inicial: grid de obras com filtro opcional por categoria."""
    obras = Obra.objects.select_related("categoria")
    categoria_atual = None

    slug = request.GET.get("categoria")
    if slug:
        categoria_atual = get_object_or_404(Categoria, slug=slug)
        obras = obras.filter(categoria=categoria_atual)

    contexto = {
        "obras": obras,
        "categorias": Categoria.objects.filter(obras__isnull=False).distinct(),
        "categoria_atual": categoria_atual,
    }
    return render(request, "galeria/lista.html", contexto)


def detalhe(request, pk):
    """Página de detalhe de uma obra."""
    obra = get_object_or_404(Obra.objects.select_related("categoria"), pk=pk)
    return render(request, "galeria/detalhe.html", {"obra": obra})
