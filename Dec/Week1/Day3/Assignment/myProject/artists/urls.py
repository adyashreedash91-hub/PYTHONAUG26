from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_artist, name='create_artist'),
    path('list/', views.get_artists, name='get_artists'),
]