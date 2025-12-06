from django.shortcuts import render, redirect, get_object_or_404
from .models import trade
from .forms import tradeform

# View for making an offer on an item, uses forms.py
def makeoffer(request, slug):
    if request.method == 'POST':
        form = tradeform(request.POST)
        if form.is_valid():
            tradeoffer = form.save(commit=False)
            tradeoffer.USER_OFFERING = request.user.username
            tradeoffer.save()
        return redirect('feed')
    else:
        form = tradeform()
    context = {'form':form}
    return render(request, 'tradeoffer.html', context)