from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from .models import UserProfile
from .forms import ProfilePicForm

@login_required
def user_page(request):
    # ensure profile exists
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfilePicForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect(reverse('user_page'))
    else:
        form = ProfilePicForm(instance=profile)

    return render(request, 'user_profile/user_page.html', {
        'profile': profile,
        'form': form,
    })