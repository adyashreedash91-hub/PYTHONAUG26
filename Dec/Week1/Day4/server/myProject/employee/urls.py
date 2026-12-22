
# from django.urls import path
# from . import views

# urlpatterns = [
#     path('employee/create/', views.create_employee, name='create_employee'),
# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('employee/create/', views.create_employee, name='create_employee'),
# ]
from django.urls import path
from . import views

urlpatterns = [
    path('employee/create/', views.create_employee, name='create_employee'),
     path('employee/list/', views.get_employee, name='get_employee'),
    path('employee/edit/<int:id>/', views.edit_employee, name='edit_employee'),
    path('employee/delete/<int:id>/', views.delete_employee, name='delete_employee'),
]