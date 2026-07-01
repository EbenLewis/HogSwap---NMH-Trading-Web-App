# from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
# from django.core.exceptions import ValidationError

# class NMHSocialAccountAdapter(DefaultSocialAccountAdapter):
#     def pre_social_login(self, request, sociallogin):
#         email = sociallogin.account.extra_data.get('email', '')
#         if not email.endswith('@nmhschool.org'):
#             raise ValidationError('Only @nmhschool.org accounts are allowed.')