from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.dateparse import parse_datetime
from django.contrib import messages

from .models import Offer
from listings.models import Listing
from .forms import OfferForm


# View for making an offer on an item, uses forms.py
@login_required
def make_offer(request, slug):
    listing = get_object_or_404(Listing, slug=slug)

    if request.method == 'POST':
        form = OfferForm(request.POST, request.FILES)  # include request.FILES for image upload
        if form.is_valid():
            tradeoffer = form.save(commit=False)
            tradeoffer.listing = listing
            tradeoffer.sender = request.user
            tradeoffer.receiver = listing.owner
            tradeoffer.save()  # uploaded file saved because request.FILES was provided
            messages.success(request, "Your offer has been sent!")
            return redirect('listing-details', slug=slug)
    else:
        form = OfferForm()

    context = {
        'form': form,
        'listing': listing,  # pass listing so template can show which item you're offering on
    }
    return render(request, 'trades/tradeoffer.html', context)


@login_required
def my_offers(request):
    # get offers the logged in user has sent
    sent_offers = Offer.objects.filter(sender=request.user)

    # get offers the logged in user has received
    received_offers = Offer.objects.filter(receiver=request.user)

    context = {
        'sent_offers': sent_offers,
        'received_offers': received_offers,
    }
    return render(request, 'trades/my_offers.html', context)


# view for accepting the offer
@login_required
def accept_offer(request, slug):
    """
    Changes offer status to 'accepted' when the form is submitted and saves to database.
    """
    offer = get_object_or_404(Offer, slug=slug)
    action = 'Accept offer'

    if request.method == 'POST':
        offer.status = 'accepted'
        offer.save()
        messages.info(request, "You've accepted the offer, propose a meetup time.")
        return redirect('propose-meetup', slug=slug)

    context = {'action': action, 'offer': offer}
    return render(request, 'trades/accept_reject_offer.html', context)


# view for rejecting the offer
@login_required
def reject_offer(request, slug):
    """
    Changes offer status to 'rejected' when the form is submitted and saves to database.
    """
    offer = get_object_or_404(Offer, slug=slug)
    action = 'Reject offer'

    if request.method == 'POST':
        offer.status = 'rejected'
        offer.save()
        messages.info(request, "You've rejected the offer.")
        return redirect('propose-meetup', slug=slug)

    context = {'action': action, 'offer': offer}
    return render(request, 'trades/accept_reject_offer.html', context)


# view for proposing meetup
@login_required
def propose_meetup(request, slug):
    """
    Changes offer location and meet time to the user submission,
    sets offer status to 'meetup_proposed'.
    """
    offer = get_object_or_404(Offer, slug=slug)

    if request.user not in [offer.sender, offer.receiver]:
        messages.error(request, 'You do not have permission to propose meetup')
        return redirect('my-offers')

    if request.method == 'POST':
        offer.location = request.POST.get('location')
        meet_time_str = request.POST.get('meet_time')
        if meet_time_str:
            offer.meet_time = parse_datetime(meet_time_str)
        offer.proposed_by = request.user
        offer.status = 'meetup_proposed'
        offer.save()

        messages.info(request, 'Offer proposed! Waiting for response.')
        return redirect('my-offers')

    return render(request, 'trades/propose_meetup.html', {'offer': offer})


@login_required
def confirm_meetup(request, slug):
    offer = get_object_or_404(Offer, slug=slug, status='meetup_proposed')

    if request.method == 'POST':
        if request.user == offer.proposed_by:
            messages.error(request, "Wait for the other person to confirm.")
            return redirect('my-offers')

        offer.status = 'scheduled'
        offer.save()
        messages.success(request, "Meetup confirmed! See you there.")
        return redirect('my-offers')

    return render(request, 'trades/confirm_meetup.html', {'offer': offer})


@login_required
def complete_offer(request, offer_id):
    if request.method != 'POST':
        messages.error(request, "Invalid request.")
        return redirect('my-offers')

    offer = get_object_or_404(Offer, id=offer_id, status='scheduled')

    if request.user == offer.sender:
        offer.sender_confirmed_completion = True
    elif request.user == offer.receiver:
        offer.receiver_confirmed_completion = True
    else:
        messages.error(request, "You're not part of this offer.")
        return redirect('my-offers')

    if offer.sender_confirmed_completion and offer.receiver_confirmed_completion:
        offer.status = 'completed'
        messages.success(request, "Exchange completed!")
    else:
        messages.success(request, "Confirmation received. Waiting for the other person.")

    offer.save()
    return redirect('my-offers')
def trading_rules(request):
    return render(request, 'trades/trading_rules.html')
