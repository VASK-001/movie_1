from django.contrib import admin
from .models import Movie  # Импортируем нашу модель

# Регистрируем модель Movie для отображения в админке
admin.site.register(Movie)