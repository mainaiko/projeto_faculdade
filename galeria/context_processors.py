from django.conf import settings


def artista(request):
    """Disponibiliza nome e bio do artista em todos os templates."""
    return {
        "ARTISTA_NOME": settings.ARTISTA_NOME,
        "ARTISTA_BIO": settings.ARTISTA_BIO,
    }
