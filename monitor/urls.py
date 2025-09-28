from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('water/update/', views.update_level, name='update_level'),
    path('water/command/', views.command_view, name='command_view'),
    path('water/set_command/', views.set_command, name='set_command'),
]
