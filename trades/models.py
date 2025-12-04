from django.db import models

class trade(models.Model):
    USER_OFFERING  = models.CharField(max_length=120)
    USER_RECIEVING = models.CharField(max_length=120)
    USER_OFFER_MESSAGE = models.CharField(max_length=1000)
    USER_OFFER_LOCATION = models.CharField(max_length=200)
    USER_OFFER_ITEM = models.CharField(max_length=300)
    TIME_OFFERED = models.DateTimeField(auto_now_add=True)
    


