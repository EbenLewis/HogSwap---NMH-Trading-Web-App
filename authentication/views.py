from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .models import CustomUser

def signup_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('feed')
    else:
        form = CustomUserCreationForm()

    return render(request, 'authentication/login_register.html', {'form': form})

def login_view(request):
    page = 'login'

    if request.user.is_authenticated:
        return redirect('feed')

    if request.method == 'POST':
        email = request.POST.get('email').lower()
        password = request.POST.get("password")

        try:
            user = CustomUser.objects.get(email=email)
        except Exception:
            messages.error(request, "User not found")

        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Logged in succesfully.")
            return redirect('feed')
        else:
            messages.error(request, "Incorrect username or password")

    context = {'page':page}
    return render(request, 'authentication/login_register.html', context)

def logout_view(request):
    logout(request)
    return redirect('feed')