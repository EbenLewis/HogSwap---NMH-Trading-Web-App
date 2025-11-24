from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from trades import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # ✅ correct root URL
    path('trade/', include('trades.urls')),
    path('user/', include('user_profile.urls')),
]


if settings.DEBUG:
    # Include django_browser_reload URLs only in DEBUG mode
    urlpatterns += [
        path("__reload__/", include("django_browser_reload.urls")),
    ]
