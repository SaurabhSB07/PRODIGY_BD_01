from django.urls import path
from .views import UserListCreateView, UserDetailView

urlpatterns = [
    path('users/', UserListCreateView.as_view()),
    path('users/<str:user_id>/', UserDetailView.as_view()),
]
