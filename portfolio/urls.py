from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Painel do Artista"
admin.site.site_title = "Painel do Artista"
admin.site.index_title = "Gerencie suas obras e categorias"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("galeria.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
