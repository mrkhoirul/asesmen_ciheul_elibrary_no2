from django.urls import path

from .views import RegisterView, CustomLoginView, CustomLogoutView

urlpatterns = [
    path('auth/login/', CustomLoginView.as_view(), name='login'),
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/logout/', CustomLogoutView.as_view(), name='logout'),
]