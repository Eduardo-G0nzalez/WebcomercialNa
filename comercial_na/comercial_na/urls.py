"""
URL configuration for comercial_na project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from comercial_na_page.views import home_view, contacto_view, mensaje_enviado_view
from comercial_na_page import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('producto/<int:producto_id>/', views.producto_detalle, name='producto_detalle'),
    path('productos/', views.productos_view, name='productos'),
    path('productos/categoria/<slug:slug>/', views.productos_view, name='productos_por_categoria'),
    path('contacto/', contacto_view, name='contacto'),
    path('mensaje-enviado/', mensaje_enviado_view, name='mensaje_enviado'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
