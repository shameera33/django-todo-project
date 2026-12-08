from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/html/', views.html_task_form, name='html_form'),
    path('add/django/', views.django_task_form, name='django_form'),
    path('success/', views.success, name='success'),
]