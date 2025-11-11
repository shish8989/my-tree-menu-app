# menu_app/models.py
from django.db import models
from django.core.exceptions import ValidationError

class Menu(models.Model):
    """
    Модель для хранения отдельного меню (например, 'main_menu', 'footer_menu').
    """
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text="Уникальное имя меню, используется в template tag."
    )

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    """
    Модель для хранения пункта меню.
    """
    title = models.CharField(
        max_length=200,
        help_text="Отображаемый текст пункта меню."
    )
    # Поле для именованного URL (например, 'home')
    named_url = models.CharField(
        max_length=200,
        blank=True,
        help_text="Именованный URL Django (например, 'home')."
    )
    # Поле для явного URL (например, '/about/')
    explicit_url = models.CharField(
        max_length=200,
        blank=True,
        help_text="Явный URL (например, '/about/')."
    )
    # Ссылка на родительский пункт (для создания дерева)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children'
    )
    # Ссылка на общее меню
    menu = models.ForeignKey(
        Menu,
        on_delete=models.CASCADE,
        related_name='items'
    )

    def clean(self):
        """
        Кастомная валидация: либо named_url, либо explicit_url должен быть заполнен, но не оба.
        """
        if not self.named_url and not self.explicit_url:
            raise ValidationError('Должен быть указан либо именованный URL, либо явный URL.')
        if self.named_url and self.explicit_url:
            raise ValidationError('Нельзя указывать и именованный, и явный URL одновременно.')

    def get_url(self):
        """
        Возвращает вычисленный URL для ссылки.
        """
        if self.named_url:
            try:
                from django.urls import reverse
                return reverse(self.named_url)
            except:
                # Если именованный URL недействителен, возвращаем его как есть или пустую строку
                # В реальных приложениях стоит логировать такие ошибки
                return self.named_url
        elif self.explicit_url:
            return self.explicit_url
        return "#"

    def __str__(self):
        return self.title

    class Meta:
        # Обеспечивает уникальность имени пункта в пределах одного меню и его родителя
        # Это помогает избежать дубликатов на одном уровне вложенности
        unique_together = ('menu', 'parent', 'title')