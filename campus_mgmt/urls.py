from django.contrib import admin
from django.urls import path, include
from analytics.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('analytics.urls')),
    path('resources/', include('resources.urls')),
    path('accounts/', include('accounts.urls')),
    path('academics/', include('academics.urls')),
]
