# menu_app/admin.py
from django.contrib import admin
from .models import Menu, MenuItem

class MenuItemInline(admin.TabularInline):
    """
    Позволяет редактировать пункты меню прямо внутри страницы редактирования Menu.
    """
    model = MenuItem
    extra = 0 # Не добавляем лишних пустых строк при редактировании
    fk_name = 'menu' # Указывает, что ForeignKey указывает на Menu
    fields = ('title', 'named_url', 'explicit_url', 'parent')
    # exclude = ('menu',) # menu автоматически заполняется при сохранении MenuAdmin

@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('name',) # Отображает имя меню в списке
    inlines = [MenuItemInline] # Подключает inline редактор пунктов

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'menu', 'parent', 'named_url', 'explicit_url')
    list_filter = ('menu',) # Фильтр по меню в списке пунктов
