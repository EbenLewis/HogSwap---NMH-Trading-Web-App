from django.db import models
from django.utils.text import slugify
from listings.models import Listing

#model for the trade offer
class trade(models.Model):
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE)
    USER_OFFERING  = models.CharField(max_length=120)
    USER_RECIEVING = models.CharField(max_length=120, blank=True, null= True)
    USER_OFFER_MESSAGE = models.CharField(max_length=1000)
    USER_OFFER_LOCATION = models.CharField(max_length=200)
    USER_OFFER_ITEM = models.CharField(max_length=300)
    USER_HANDOFF_TIME = models.IntegerField()
    TIME_OFFERED = models.DateTimeField(auto_now_add=True)

    slug = models.SlugField(unique=True, blank=True)
    #save function
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(f"{self.USER_OFFERING}")
            slug = base_slug
            while trade.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{offernumber}"
                offernumber += 1
        self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.USER_OFFERING} offering {self.USER_OFFER_ITEM}"