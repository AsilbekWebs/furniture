from django.urls import path
from .views import *

urlpatterns = [
    path('list/', FurnitureList.as_view(), name='furniture-list'),
    path('detail/<int:pk>/', FurnitureDetail.as_view(), name='furniture-detail'),
    path('created/', FurnitureCreated.as_view(), name='furniture-created'),
    path('delete/<int:pk>/',FurnitureDelete.as_view(), name='furniture-delete'),
    path('update/<int:pk>/', FurnitureUpdate.as_view(), name='furniture-update'),

]   