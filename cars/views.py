from django.shortcuts import render, redirect
from .models import Car
from .forms import CarForm
from django.views import View
# Create your views here.


class CarsView(View):
    def get(self, request):
        search_query = request.GET.get('q', '')
        if search_query:
            cars = Car.objects.filter(model__icontains=search_query) | \
                Car.objects.filter(plate__icontains=search_query)
        else:
            cars = Car.objects.all()
        return render(request, 'cars/cars_list.html', {'cars': cars})


class NewCar(View):
    def get(self, request):
        form = CarForm()
        return render(request, 'cars/new_car.html', {'form': form})

    def post(self, request):
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('cars_list')
        return render(request, 'cars/new_car.html', {'form': form})
"""
def cars_list(request):
    search_query = request.GET.get('q', '')
    if search_query:
        cars = Car.objects.filter(model__icontains=search_query) | \
            Car.objects.filter(plate__icontains=search_query)
    else:
        cars = Car.objects.all()
    return render(request, 'cars/cars_list.html', {'cars': cars})


def car_new(request):
    cars_form = CarForm(request.POST or None, request.FILES or None)
    if request.method == 'POST':
      if cars_form.is_valid():
          cars_form.save()
          return redirect('cars_list')
    else:
        cars_form = CarForm()
    return render(request, 'cars/new_car.html', {'form': cars_form})

"""