from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Listing
from .forms import ListingForm

def feed(request):
    q = request.GET.get("q") if request.GET.get("q") != None else ""

    listings = Listing.objects.filter(
        Q(title__icontains=q) |
        Q(description__icontains=q) |
        Q(category__icontains=q)
    ).distinct()
    context = {'listings':listings, 'categories':Listing.CATEGORY_CHOICES}
    return render(request, 'listings/feed.html', context)

def item_details(request, slug):
    listing = get_object_or_404(Listing, slug=slug)
    context = {'listing':listing}
    
    return render(request, 'listings/item_details.html', context)

@login_required
def post_item(request):
    if request.method == 'POST':
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.owner = request.user
            listing.save()
            return redirect('feed')
    else:
        form = ListingForm()
    context = {'form':form}
    return render(request, 'listings/post_item.html', context)

def about(request):
    return render(request, 'listings/about.html')

#edit listing (only appears if listing belongs to user)
def edit_listing(request, slug):
    instance = get_object_or_404(Listing, slug=slug)
    if request.method == 'POST':
        form = ListingForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.save()
            return redirect('feed')
    else:
        form = ListingForm(instance=instance)
    context = {'form':form}
    return render(request, 'listings/edit_item.html', context)

#delete listing (button only appears if the user is logged )
def delete_listing(request, slug):
    instance = get_object_or_404(Listing, slug=slug)
    
    if request.method == 'POST':
        confirmation = request.POST.get('confirm')
        if confirmation == 'delete':
            instance.delete()
            return redirect('feed')
        else:
            return redirect("listing-details", slug=slug)
    context = {'listing':instance}
    return render(request, 'listings/confirm_delete.html', context)

        
    
