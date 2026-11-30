# birthday/views.py
from django.urls import reverse_lazy
from django.views.generic import (CreateView, DeleteView, DetailView, ListView, UpdateView,)
from django.contrib.auth.views import LogoutView

from .forms import BirthdayForm
from .models import Birthday
from .utils import calculate_birthday_countdown

class LogoutGetView(LogoutView):
    """LogoutView, разрешающий GET-запросы (для учебного проекта)."""
    http_method_names = ['get', 'post', 'options']

    
class BirthdayListView(ListView):
    model = Birthday
    ordering = 'id'
    paginate_by = 10
    context_object_name = 'birthdays'

class BirthdayMixin:
    model = Birthday
    success_url = reverse_lazy('birthday:list')


class BirthdayCreateView(BirthdayMixin, CreateView):
    form_class = BirthdayForm


class BirthdayUpdateView(BirthdayMixin, UpdateView):
    form_class = BirthdayForm


class BirthdayDeleteView(BirthdayMixin, DeleteView):
    pass


class BirthdayDetailView(DetailView):
    model = Birthday

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['birthday_countdown'] = calculate_birthday_countdown(
            self.object.birthday
        )
        return context