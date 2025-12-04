from django.urls import path
from . import views

urlpatterns = [
    path('user/', views.user_page, name='user_page'),  # this makes /user/ work
]