# contatos/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_contatos, name='listar_contatos'),
    path('novo/', views.criar_contato, name='criar_contato'),
    path('editar/<int:pk>/', views.atualizar_contato, name='atualizar_contato'),
    path('deletar/<int:pk>/', views.deletar_contato, name='deletar_contato'), # Adicionada
]