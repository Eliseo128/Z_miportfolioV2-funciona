# backend_portafolio/urls.py

from django.contrib import admin
from django.urls import path, include  # <-- Asegúrate de importar 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_portafolio.urls')),  # <-- AÑADIR ESTA LÍNEA
]