from django import forms
from .models import Offer

#form for making and offer. Requires user enter item, a meeting time & location, and a message to the listing owner.
class OfferForm(forms.ModelForm):
    class Meta:
        model = Offer

        fields = [
            'offered_item',
            'message',
            'location',
            'meet_time',
        ]

        labels = {
            'offered_item': '',
            'message': '',
            'location': '',
            'meet_time': '',
        }

        widgets = {
            "offered_item": forms.TextInput(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] mt-4",
                "placeholder": "Item Offered for Trade"
            }),
            "message": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] h-32 mt-4",
                "placeholder": "Message to Listing Owner"
            }),
            "location": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] h-24 mt-4",
                "placeholder": "Where would you like to meet?"
            }),
            "meet_time": forms.NumberInput(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] h-24 mt-4",
                "placeholder": "When would you like to meet?"
            }),
        }