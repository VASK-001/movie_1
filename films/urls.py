from django.urls import path
from . import views

app_name = 'films'  # Пространство имен для приложения

urlpatterns = [
    path('add/', views.add_movie, name='add_movie'),      # Страница добавления
    path('', views.movie_list, name='movie_list'),        # Главная страница со списком
]