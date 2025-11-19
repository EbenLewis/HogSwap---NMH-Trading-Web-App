from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from .models import Listing
from .forms import ListingForm

def feed(request):
    listings = Listing.objects.all()
    context = {"listings":listings}
    return render(request, 'listings/feed.html', context)

def item_details(request, slug):
    listing = get_object_or_404(Listing, slug=slug)
    context = {"listing":listing}
    return render(request, 'listings/item_details.html', context)

# @login_required(login_url=reverse_lazy('auth:login'))
def post_item(request):
    if request.method == 'POST':
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.save()
            return redirect('feed')
    else:
        form = ListingForm()
    context = {'form':form}
    return render(request, 'listings/post_item.html', context)

def about(request):
    return render(request, "listings/about.html")
