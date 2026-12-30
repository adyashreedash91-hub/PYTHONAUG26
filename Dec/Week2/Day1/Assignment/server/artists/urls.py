from django.urls import path
from . import views


urlpatterns = [

    path('create', views.create_artist, name='create_artist'),

    path('get', views.artist_list, name='artist_list'),

    path('edit/<int:id>', views.edit_artist, name='edit_artist'),

    path('delete/<int:id>', views.delete_artist, name='delete_artist'),

]