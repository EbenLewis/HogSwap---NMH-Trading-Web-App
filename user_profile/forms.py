from django import forms
from .models import UserProfile

class ProfilePicForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['bio', 'profile_pic']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'class': 'w-full p-2 border rounded'}),
            'display_name': forms.TextInput(attrs={'class': 'w-full p-2 border rounded text-center'}),
        }
