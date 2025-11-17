from django.shortcuts import render, redirect
from .forms import ListingForm

def feed(request):
    return render(request, 'listings/feed.html')

def item_details(request):
    context = {}
    return render(request, 'listings/item_details.html', context)

def post_item(request):
    if request.method == 'POST':
        form = ListingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('feed')
    else:
        form = ListingForm()
    context = {'form':form}
    return render(request, 'listings/post_item.html', context)