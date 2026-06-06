from django.urls import path
from .views import *

urlpatterns = [
    path('list/', Furniture_list, name='list'),  # Qavslar olib tashlandi
    path('detail/<int:pk>/', Furniture_detail, name='detail'),
    path('created/', Furniture_created, name='created'),
    path('delete/<int:pk>/', Furniture_delete, name='delete'),
    path('update/<int:pk>/', Furniture_update, name='update'),
]