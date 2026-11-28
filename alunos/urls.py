from django.contrib import admin
from django.urls import path
from alunos import views


app_name="alunos"

urlpatterns = [
  
    path('', views.inicio, name="inicio"),
    path('cursos/',views.cursos,name= "cursos"),
    path('sobre/', views.sobre, name= "sobre"),
    path('painel/cursos/', views.painel_cursos, name= "painel_cursos"),
    path('painel/cursos/novo', views.cursos_criar, name= "cursos_criar"),
    path('painel/cursos/<int:pk>/editar/', views.cursos_editar, name= "cursos_editar"),
    path('painel/cursos/<int:pk>/deletar/', views.cursos_deletar, name= "cursos_deletar"),
]