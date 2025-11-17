from django.urls import path
from . import views

urlpatterns = [
    path('profile/<str:username>/', views.view_profile, name='view_profile'),
    path('profile/<str:username>/', views.user_profile, name='user_profile'),
    path('projects/', views.project_list, name='project_list'),


]

