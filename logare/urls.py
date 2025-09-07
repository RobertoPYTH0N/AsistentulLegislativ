"""
URL configuration for logare project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.urls import path
from account import views
from django.conf import settings
from django.conf.urls.static import static
from account.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('acasa', views.cautare_legislatie, name='home'),
    path('register/', views.register_view, name='register'),
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('lege/<int:pk>/', views.detalii_lege, name='detalii_lege'),
    path('salveaza_lege/<int:lege_id>/', views.salveaza_lege, name='salveaza_lege'),
    path('legi-salvate/', views.legi_salvate, name='legi_salvate'),
    path('sterge-lege/<int:lege_id>/', views.sterge_lege_salvata, name='sterge_lege_salvata'),
    path('utilizare', views.utilizare, name='utilizare'),
    path('desprenoi', views.desprenoi, name='desprenoi'),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)