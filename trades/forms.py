from django import forms
from .models import trade

class tradeform(forms.ModelForm):
    class Meta:
        model = trade
        fields = [
            'USER_OFFER_ITEM',
            'USER_OFFER_MESSAGE',
            'USER_OFFER_LOCATION',
        ]
        labels = {
            "offered item": "",
            "item offer message": "",
            "trade handoff location": "",
            "trade handoff time" : "",
            }
        widgets = {
            "offered_item": forms.TextInput(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:ring-2 focus:ring-blue-500 mt-4",
                "placeholder": "Item Offered for Trade"
            }),
            "item_offer_message": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:ring-2 focus:ring-blue-500 h-32 mt-4",
                "placeholder": "Message to Listing Owner"
            }),
            "trade_handoff_location": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:ring-2 focus:ring-blue-500 h-24 mt-4",
                "placeholder": "Where would you like to meet?"
            }),
            "trade_handoff_time": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:ring-2 focus:ring-blue-500 h-24 mt-4",
                "placeholder": "When would you like to meet?"
            }),
        }