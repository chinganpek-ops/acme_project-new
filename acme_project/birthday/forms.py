# birthday/forms.py
from django import forms
from django.core.exceptions import ValidationError

# Импортируем класс модели Birthday
from .models import Birthday, Congratulation, Tag


BEATLES = {
    'Джон Леннон',
    'Пол Маккартни',
    'Джордж Харрисон',
    'Ринго Старр',
}

# Для использования формы с моделями меняем класс на forms.ModelForm
class BirthdayForm(forms.ModelForm):
    # Удаляем все описания полей

    # Все настройки задаём в подклассе Meta
    class Meta:
        model = Birthday
        fields = ('first_name', 'last_name', 'birthday', 'image', 'tags')
        widgets = {
            'birthday': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'},
            ),
        }


class CongratulationForm(forms.ModelForm):

    class Meta:
        model = Congratulation
        fields = ('text',) 


    def clean_first_name(self):
        # Получаем значение имени из словаря очищенных данных
        first_name = self.cleaned_data['first_name']
        # Разбиваем полученную строку по пробелам 
        # и возвращаем только первое имя
        return first_name.split()[0]

    def clean(self):
        cleaned_data = super().clean()
        first_name = cleaned_data.get('first_name')
        last_name = cleaned_data.get('last_name')

        if (
            first_name
            and last_name
            and f'{first_name} {last_name}' in BEATLES
        ):
            raise ValidationError(
                'Мы тоже любим Битлз, но введите, пожалуйста, '
                'настоящее имя!',
            )

        return cleaned_data
