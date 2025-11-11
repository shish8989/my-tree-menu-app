from django import template
from django.urls import reverse, NoReverseMatch
from ..models import Menu, MenuItem

register = template.Library()

@register.inclusion_tag('menu_app/menu.html', takes_context=True)
def draw_menu(context, menu_name):
    """
    Template tag для отрисовки меню по его имени.
    """
    request = context['request']
    current_url = request.path

    try:
        # 8) Ровно 1 запрос к БД: используем prefetch_related для получения
        # всех пунктов меню и их детей за один запрос.
        menu = Menu.objects.prefetch_related('items__children').get(name=menu_name)
    except Menu.DoesNotExist:
        # Если меню с таким именем не найдено, возвращаем пустое дерево
        return {'menu_items': [], 'current_url': current_url, 'menu_name': menu_name}

    # Получаем корневые элементы (без родителя)
    root_items = menu.items.filter(parent=None).order_by('id') # или другое поле сортировки

    # Найдем активный пункт
    active_item = find_active_item(root_items, current_url)

    # Построим дерево с флагами активности и развернутости
    menu_tree = build_menu_tree(root_items, active_item, current_url)

    return {
        'menu_items': menu_tree,
        'current_url': current_url,
        'menu_name': menu_name,
    }

def find_active_item(items, current_url):
    """
    Рекурсивно ищет активный пункт меню по текущему URL.
    """
    for item in items:
        item_url = item.get_url() # Используем метод модели для получения URL
        if item_url == current_url:
            return item

        # Рекурсивно проверяем детей
        active_child = find_active_item(item.children.all(), current_url)
        if active_child:
            return active_child

    return None

def build_menu_tree(items, active_item, current_url):
    """
    Рекурсивно строит дерево пунктов меню с флагами активности и развернутости.
    """
    tree = []
    for item in items:
        is_active = (item == active_item)
        # 2) Все, что над выделенным (родители активного), развернуто.
        # Также развернут первый уровень под активным.
        is_expanded = is_active or is_parent_of_active(item, active_item) or is_child_of_active(item, active_item)

        # Рекурсивно строим дерево для детей, если текущий пункт развернут
        children = build_menu_tree(item.children.all(), active_item, current_url) if is_expanded else []

        tree.append({
            'item': item,
            'url': item.get_url(), # Используем метод модели
            'is_active': is_active,
            'is_expanded': is_expanded,
            'children': children,
        })
    return tree

def is_parent_of_active(item, active_item):
    """Проверяет, является ли item родителем активного пункта."""
    if not active_item:
        return False
    parent = active_item.parent
    while parent:
        if parent == item:
            return True
        parent = parent.parent
    return False

def is_child_of_active(item, active_item):
    """Проверяет, является ли item первым уровнем вложенности под активным пунктом."""
    return active_item is not None and item.parent == active_item
