from django import forms
from .models import Movie


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie  # Указываем, какую модель to use
        fields = '__all__'  # Используем все поля модели

        # Необязательно: можно задать свои виджеты (элементы формы)
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'review': forms.Textarea(attrs={'rows': 4}),
            'actors': forms.Textarea(attrs={'rows': 3}),
        }