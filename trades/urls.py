from django.urls import path
import views
url_patterns = [
    path('makeoffer/<slug:slug>', views.makeoffer,  )

]