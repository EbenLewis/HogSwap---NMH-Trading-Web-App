from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import get_user_model
from .models import UserProfile
from listings.models import Listing

CustomUser = get_user_model()
from .forms import ProfilePicForm

def user_page(request, email):
    user_obj = get_object_or_404(CustomUser, email=email)
    profile, _ = UserProfile.objects.get_or_create(user=user_obj)
    listings= Listing.objects.filter(owner=user_obj)

    is_owner = request.user == user_obj

    if request.method == 'POST' and is_owner:
        form = ProfilePicForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('/', email=email)
    else:
        form = ProfilePicForm(instance=profile) if is_owner else None

    return render(request, 'user_profile/user_page.html', {
        'profile': profile,
        'form': form,
        'is_owner': is_owner,
        'user_obj': user_obj,
        'listings' : listings,
    })

