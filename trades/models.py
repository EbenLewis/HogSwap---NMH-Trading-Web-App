from django.db import models
from django.utils.text import slugify

class trade(models.Model):
    USER_OFFERING  = models.CharField(max_length=120)
    USER_RECIEVING = models.CharField(max_length=120, blank=True, null= True)
    USER_OFFER_MESSAGE = models.CharField(max_length=1000)
    USER_OFFER_LOCATION = models.CharField(max_length=200)
    USER_OFFER_ITEM = models.CharField(max_length=300)
    USER_HANDOFF_TIME = models.IntegerField()
    TIME_OFFERED = models.DateTimeField(auto_now_add=True)

    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.USER_OFFERING}-{self.USER_OFFER_ITEM}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.USER_OFFERING} offering {self.USER_OFFER_ITEM}"
    


