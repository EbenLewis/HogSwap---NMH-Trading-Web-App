from django.urls import path
from . import views

urlpatterns = [
    path('makeoffer/<slug:slug>', views.make_offer, name="tradeoffer"),
    path('my-offers/', views.my_offers, name = "my-offers"),
]
