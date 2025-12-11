from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed, name='feed'),
    path('post-listing/', views.post_item, name='post-listing'),
    path('listing-details/<slug:slug>/', views.item_details, name='listing-details'),
    path('about/', views.about, name='about'),
    path('edit_listing/<slug:slug>/', views.edit_listing, name='edit-listing'),
    path('delete_listing/<slug:slug>/', views.delete_listing, name='delete-listing')
]