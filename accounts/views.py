from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

# Create your views here.
def user_register(request):
    if request.method == "POST":
        user_form = UserCreationForm(request.POST)
        if user_form.is_valid():
            user_form.save()
            return redirect('user_login')
    else:
        user_form = UserCreationForm() 
    return render(request, 'accounts/register.html', {'user_form': user_form})

def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('cars_list')
        else:
            user_form = AuthenticationForm()
    else:
        user_form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'user_form': user_form})
            
def user_logout(request):
    logout(request)
    return redirect('cars_list')