from django.shortcuts import render, redirect, get_object_or_404
from .models import trade
from .forms import tradeform

# View for making an offer on an item
def makeoffer(request):
    form = tradeform(request.POST, request.FILES)
    if request.method == 'POST':
        if form.is_valid():
            tradeoffer = form.save(commit=False)
            tradeoffer.USER_OFFERING = request.user.username
            tradeoffer.save()
        return redirect('feed')
    else:
        form = tradeform()
    context = {'form':form}
    return render(request, 'trades/templates/tradeoffer.html', context)


def item_details(request, slug):
    Trade = get_object_or_404(trade, slug=slug)
    context = {'Trade offer':Trade}
