from django.urls import path
from . import views

urlpatterns = [
    path('students/get', views.get_students),
]