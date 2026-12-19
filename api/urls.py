from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import SignUpView, LoginView, LogoutView, TaskViewSet

router = DefaultRouter()
router.register('tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='api_signup'),
    path('login/', LoginView.as_view(), name='api_login'),
    path('logout/', LogoutView.as_view(), name='api_logout'),
    path('', include(router.urls)),
]