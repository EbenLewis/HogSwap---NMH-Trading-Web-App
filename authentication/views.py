from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .models import CustomUser

def signup_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)

        email = request.POST.get("email", "").lower()
        password = request.POST.get("password1", "")

        # 1. Require NMH email
        if not email.endswith("@nmhschool.org"):
            messages.error(request, "You must use an NMH email (@nmhschool.org).")
            return redirect('register')

        # 2. Prevent duplicate accounts
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "This email is already registered. Please log in.")
            return redirect('login')

        # 3. Validate form normally
        if form.is_valid():
            user = form.save(commit=False)
            user.email = email
            user.username = email  # use email as username
            user.set_password(password)
            user.save()

            messages.success(request, "Account created! Please log in.")
            return redirect('login')

        else:
            messages.error(request, "Invalid signup information.")
            return redirect("register")

    else:
        form = CustomUserCreationForm()

    return render(request, 'authentication/login_register.html', {
        'form': form,
        'page': 'register'
    })

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Handle empty fields
        if not email or not password:
            messages.error(request, "Email and password are required.")
            return redirect('login')

        email = email.lower()

        # Require NMH email
        if not email.endswith("@nmhschool.org"):
            messages.error(request, "You must use an NMH email.")
            return redirect('login')

        # Does user exist?
        try:
            user = CustomUser.objects.get(email=email)
        except CustomUser.DoesNotExist:
            messages.error(request, "No account found. Please sign up first.")
            return redirect('register')

        # Check password
        user = authenticate(request, email=email, password=password)
        if user is None:
            messages.error(request, "Incorrect password.")
            return redirect('login')

        login(request, user)
        return redirect('feed')
    return render(request, 'authentication/login_register.html', {'page': 'login'})

def logout_view(request):
    logout(request)
    return redirect('feed')