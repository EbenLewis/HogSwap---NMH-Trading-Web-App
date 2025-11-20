from django.urls import path
from . import views

urlpatterns = [
    path("catalog/", views.listings_catalog, name="catalog"), 
    path("", views.feed, name="feed"),
    path("post-item/", views.post_item, name="post-item"),
    path("item-details/<slug:slug>/", views.item_details, name="item-details"),
]