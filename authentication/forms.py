from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.core.exceptions import ValidationError
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['email'].label = ''
        self.fields['password1'].label = ''
        self.fields['password2'].label = ''

        self.fields['email'].widget.attrs.update({
            'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F] mt-5',
            'placeholder': 'Enter your NMH email',
        })

        self.fields['password1'].widget.attrs.update({
            'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]',
            'placeholder': 'Enter password'
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'w-full p-2 rounded-md border border-gray-300 focus:outline-none focus:ring-2 focus:ring-[#FF5A5F]',
            'placeholder': 'Confirm password'
        })

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if not email.endswith("@nmhschool.org"):
            raise ValidationError("You must use your NMH email (@nmhschool.org).")
        return email


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = ["email"]
