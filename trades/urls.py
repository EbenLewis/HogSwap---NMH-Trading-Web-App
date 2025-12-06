from django.urls import path
from . import views

app_name = "trades"

urlpatterns = [
    path('makeoffer/<slug:slug>', views.makeoffer, name = "tradeoffer")
]