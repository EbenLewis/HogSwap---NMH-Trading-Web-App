from django.urls import path
from . import views

urlpatterns = [
    path('makeoffer/<slug:slug>/', views.make_offer, name='tradeoffer'),
    path('my-offers/', views.my_offers, name='my-offers'),
    path('accept-offer/<slug:slug>/', views.accept_offer, name='accept-offer'),
    path('reject-offer/<slug:slug>/', views.reject_offer, name='reject-offer'),
    path('propose-meetup/<slug:slug>/', views.propose_meetup, name='propose-meetup'),
    path('confirm-meetup/<slug:slug>/', views.confirm_meetup, name='confirm-meetup'),
    path('complete-offer/<int:offer_id>/', views.complete_offer, name='complete-offer'),
]
# filepath: /Users/june/Documents/GitHub/HogSwap---NMH-Trading-Web-App/trades/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('makeoffer/<slug:slug>/', views.make_offer, name='tradeoffer'),
    path('my-offers/', views.my_offers, name='my-offers'),
    path('accept-offer/<slug:slug>/', views.accept_offer, name='accept-offer'),
    path('reject-offer/<slug:slug>/', views.reject_offer, name='reject-offer'),
    path('propose-meetup/<slug:slug>/', views.propose_meetup, name='propose-meetup'),
    path('confirm-meetup/<slug:slug>/', views.confirm_meetup, name='confirm-meetup'),
    path('complete-offer/<int:offer_id>/', views.complete_offer, name='complete-offer'),
]