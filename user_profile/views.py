from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import UserProfile
from .forms import ProfilePicForm

@login_required
def user_page(request):
    # Ensure profile exists
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfilePicForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()

            # Check if the submission included only a profile picture
            if 'profile_pic' in request.FILES:
                # Stay on the profile page
                return redirect('user_page')
            else:
                # Bio or other fields updated via Save button → redirect home
                return redirect('/')
    else:
        form = ProfilePicForm(instance=profile)

    return render(request, 'user_profile/user_page.html', {
        'profile': profile,
        'form': form,
    })
