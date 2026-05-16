from django.urls import path
from .views import CarsListView, NewCarCreateView, CarDetailView, CarUpdateView


urlpatterns = [
    path('', CarsListView.as_view(), name='cars_list'),
    path('new/', NewCarCreateView.as_view(), name='new_car'),
    path('detail/<int:pk>/', CarDetailView.as_view(), name='car_detail'),
    path('edit/<int:pk>/', CarUpdateView.as_view(), name='edit_car'),
]