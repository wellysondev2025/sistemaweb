from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # URLs do cardapio
    path('api/', include('cardapio.urls')),
    # URLs dos pedidos
    path('api/', include('pedidos.urls')),  # adiciona as rotas de pedidos

    path('api/usuarios/', include('usuarios.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)