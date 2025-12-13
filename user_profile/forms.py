from django import forms
from .models import UserProfile

class ProfilePicForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['profile_pic', 'bio']
        widgets = {
            'display_name': forms.TextInput(attrs={
                'class': 'w-full border-b border-gray-300 focus:outline-none focus:border-[#FF5A5F] text-xl font-semibold'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'w-full border border-gray-300 rounded-md p-2 focus:outline-none',
                'rows': 3
            }),
        }