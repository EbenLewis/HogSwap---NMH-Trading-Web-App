from django.urls import path
from . import views

urlpatterns = [
    path('logout/', views.logout_view, name='logout'),
    path('privacy/', views.privacy_view, name='privacy-policy')
]
