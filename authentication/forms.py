from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['email'].widget.attrs.update({
            'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]',
            'placeholder': 'Enter your email',
        })

        self.fields['password1'].widget.attrs.update({
            'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]',
            'placeholder': 'Enter password'
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]',
            'placeholder': 'Confirm password'
        })

class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = ["email"]

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

            self.fields['email'].widget.attrs.update({
                'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]',
                'placeholder': 'Enter your email',
            })

            self.fields['password1'].widget.attrs.update({
                'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]',
                'placeholder': 'Enter password'
            })

            self.fields['password2'].widget.attrs.update({
                'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]',
                'placeholder': 'Confirm password'
            })