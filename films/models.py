from django.db import models

# Create your models here.
class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название фильма")
    country = models.CharField(max_length=100, verbose_name="Страна")
    year = models.IntegerField(verbose_name="Год выпуска")

    GENRE_CHOICES = [
        ('com', 'Комедия'),
        ('fan', 'Фантастика'),
        ('dra', 'Драма'),
        ('hor', 'Ужасы'),
        ('act', 'Боевик'),
        ('oth', 'Другое'),
    ]
    genre = models.CharField(max_length=3, choices=GENRE_CHOICES, verbose_name="Жанр")

    description = models.TextField(verbose_name="Описание фильма")
    review = models.TextField(verbose_name="Отзыв")
    director = models.CharField(max_length=200, verbose_name="Режиссёр")
    actors = models.TextField(verbose_name="Актёры")

    def __str__(self):
        return f"{self.title} ({self.year})"

    class Meta:
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмы"