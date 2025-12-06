from django import forms
from .models import trade

#form for making and offer. Requires user enter item, a meeting time & location, and a message to the listing owner.
class tradeform(forms.ModelForm):
    class Meta:
        model = trade
        fields = [
            'USER_OFFER_ITEM',
            'USER_OFFER_MESSAGE',
            'USER_OFFER_LOCATION',
            "USER_HANDOFF_TIME"
        ]
        labels = {
            "USER_OFFER_ITEM": "",
            "USER_OFFER_MESSAGE": "",
            "USER_OFFER_LOCATION": "",
            "USER_HANDOFF_TIME": "",
        }

        widgets = {
            "USER_OFFER_ITEM": forms.TextInput(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:ring-2 focus:ring-blue-500 mt-4",
                "placeholder": "Item Offered for Trade"
            }),
            "USER_OFFER_MESSAGE": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:ring-2 focus:ring-blue-500 h-32 mt-4",
                "placeholder": "Message to Listing Owner"
            }),
            "USER_OFFER_LOCATION": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:ring-2 focus:ring-blue-500 h-24 mt-4",
                "placeholder": "Where would you like to meet?"
            }),
            "USER_HANDOFF_TIME": forms.NumberInput(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:ring-2 focus:ring-blue-500 h-24 mt-4",
                "placeholder": "When would you like to meet?"
            }),
        }