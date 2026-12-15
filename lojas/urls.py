from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('loja/<int:id>/', views.detalhes, name='detalhes'),
    path('cadastrar/', views.cadastrar, name='cadastrar'),
]