from django.contrib import admin
from django.urls import path
from catalogo import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.listar_jogos, name='listar_jogos'),
]