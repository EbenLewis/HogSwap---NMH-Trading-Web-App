from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed, name='feed'),
    path('post-item/', views.post_item, name='post-item'),
    path('item-details/<slug:slug>/', views.item_details, name='item-details'),
    path('about/', views.about, name='about'),
]
