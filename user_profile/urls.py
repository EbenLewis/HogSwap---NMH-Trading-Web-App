from django.urls import path
from . import views

urlpatterns = [
    # Add at least one valid path
    path('', views.profile_home, name='profile_home'),
]