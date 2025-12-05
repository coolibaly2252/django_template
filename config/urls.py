"""
URL configuration for django_template project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/authors/', include('authors.urls')),
]
