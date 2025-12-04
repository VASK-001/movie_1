from django.shortcuts import render, redirect
from .models import Movie
from .forms import MovieForm


# Представление для страницы добавления фильма
def add_movie(request):
    if request.method == 'POST':
        # Если форма была отправлена (POST-запрос)
        form = MovieForm(request.POST)
        if form.is_valid():  # Проверяем валидность данных
            form.save()  # Сохраняем в базу данных
            return redirect('films:movie_list')  # Перенаправляем на страницу со списком
    else:
        # Если обычный GET-запрос (просто открыли страницу)
        form = MovieForm()

    # Рендерим шаблон с формой
    return render(request, 'films/add_movie.html', {'form': form})


# Представление для страницы со списком фильмов
def movie_list(request):
    movies = Movie.objects.all().order_by('-year')  # Получаем все фильмы, сортируем по году (новые сначала)
    return render(request, 'films/movie_list.html', {'movies': movies})