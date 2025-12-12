# mod9_proyecto/urls.py
from django.contrib import admin
from django.urls import path, include # Asegúrate de importar 'include'
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='/productos/', permanent=False)),
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('productos/', include('productos.urls')), # <-- Añade esta línea
]
