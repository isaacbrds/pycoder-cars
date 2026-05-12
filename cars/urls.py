from django.urls import path
from .views import cars_list, car_new


urlpatterns = [
    path('', cars_list, name='cars_list'),
    path('new/', car_new, name='car_new'),
]