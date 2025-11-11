"""
URL configuration for tree_menu_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Простые URL, отображающие базовый шаблон
    path('', TemplateView.as_view(template_name='base.html'), name='home'),
    path('about/', TemplateView.as_view(template_name='base.html'), name='about'),
    path('services/', TemplateView.as_view(template_name='base.html'), name='services'),
    path('contact/', TemplateView.as_view(template_name='base.html'), name='contact'),
    path('services/web-design/', TemplateView.as_view(template_name='base.html'), name='web_design'),
    path('services/app-development/', TemplateView.as_view(template_name='base.html'), name='app_dev'),
]
