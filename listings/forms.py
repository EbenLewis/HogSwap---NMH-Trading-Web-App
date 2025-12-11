from django import forms
from .models import Listing

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = [
            'title',
            'description',
            'category',
            'condition',
            'desired_items',
            'image',
        ]
        labels = {
            "title": "",
            "description": "",
            "category": "",
            "condition": "",
            "desired_items": "",
            "image": "Product image",
        }
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]  mt-4",
                "placeholder": "Product name"
            }),
            "description": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] h-32 mt-4",
                "placeholder": "Product description"
            }),
            "desired_items": forms.Textarea(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] h-24 mt-4",
                "placeholder": "What are you looking to trade for? Clothing, snacks, dorm items, etc."
            }),
            "category": forms.Select(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] mt-4"
            }),
            "condition": forms.Select(attrs={
                "class": "w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] mt-4"
            }),
            "image": forms.FileInput(attrs={
                "class": "flex flex-wrap border p-2 rounded-md bg-white cursor-pointer mt-4"
            }),
        }
