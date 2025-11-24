from django.shortcuts import render, redirect
from .models import UserProfile
from .forms import ProfilePicForm

def user_page(request):
    profile = UserProfile.objects.get(user=request.user)

    if request.method == 'POST':
        form = ProfilePicForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('user_page')
    else:
        form = ProfilePicForm(instance=profile)

    return render(request, 'user_page.html', {
        'profile': profile,
        'form': form,
    })


def profile_home(request):
    return render(request, "user_profile/home.html")
