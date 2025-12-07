from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Offer
from listings.models import Listing
from .forms import OfferForm

# View for making an offer on an item, uses forms.py

@login_required
def make_offer(request, slug):
    listing = get_object_or_404(Listing, slug=slug)

    if request.method == 'POST':
        form = OfferForm(request.POST)
        if form.is_valid():
            tradeoffer = form.save(commit=False)
            tradeoffer.listing = listing
            tradeoffer.sender = request.user
            tradeoffer.receiver = listing.owner
            tradeoffer.save()
            messages.success(request, "Your offer has been sent!")
            return redirect('listing-details', slug=slug)
    else:
        form = OfferForm()

    context = {'form':form}

    return render(request, 'trades/tradeoffer.html', context)

@login_required
def my_offers(request):

    # get offers the logged in user has sent
    sent_offers = Offer.objects.filter(sender=request.user)

    # get offers the logged in user has sent
    received_offers = Offer.objects.filter(receiver=request.user)

    context = {'sent_offers': sent_offers, 'received_offers': received_offers}

    return render(request, 'trades/my_offers.html', context)