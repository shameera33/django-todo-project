
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('tasks/', views.task_list, name='task_list'),

    path(
        'tasks/edit/<int:task_id>/',
        views.edit_task,
        name='edit_task'
    ),

    path(
        'tasks/toggle/<int:task_id>/',
        views.toggle_task,
        name='toggle_task'
    ),

    path(
        'tasks/delete/<int:task_id>/',
        views.delete_task,
        name='delete_task'
    ),
]
