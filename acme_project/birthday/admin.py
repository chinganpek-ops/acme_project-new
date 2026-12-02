from django.contrib import admin

from .models import Birthday, Congratulation, Tag


@admin.register(Birthday)
class BirthdayAdmin(admin.ModelAdmin):
    """Админка дней рождения."""

    list_display = ('id', 'first_name', 'last_name', 'birthday')
    list_filter = ('birthday',)
    search_fields = ('first_name', 'last_name')


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    """Админка тегов."""

    list_display = ('id', 'tag')
    search_fields = ('tag',)


@admin.register(Congratulation)
class CongratulationAdmin(admin.ModelAdmin):
    """Админка поздравлений."""

    list_display = ('id', 'birthday', 'author', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('text',)