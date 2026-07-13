from django.shortcuts import redirect
from django.contrib.auth import logout
from django.template.loader import get_template
from django.shortcuts import render


def logout_view(request):
    logout(request)
    return redirect('feed')

def privacy_view(request):
    return render(request,"privacy_policy.html")