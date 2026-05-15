from django.urls import path
from .views import NewCar, CarsView


urlpatterns = [
    path('', CarsView.as_view(), name='cars_list'),
    path('new/', NewCar.as_view(), name='new_car'),
]