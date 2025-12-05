from django.urls import path
from . import views

app_name = 'authors'

urlpatterns = [
    path('', views.create_author, name='create-author'),
]
