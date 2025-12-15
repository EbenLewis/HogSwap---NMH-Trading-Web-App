from django.db import models
from django.utils.text import slugify
from listings.models import Listing
from authentication.models import CustomUser


# model for the trade offer
class Offer(models.Model):
    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name='offers'
    )
    sender = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='sent_offers'
    )
    receiver = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='received_offers'
    )

    message = models.TextField(max_length=1000, blank=True, null=True)
    offered_item = models.CharField(max_length=300)
    offered_image = models.ImageField(
        upload_to='offers/%Y/%m/%d/',
        blank=True,
        null=True
    )

    created = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('accepted', 'Accepted'),
            ('rejected', 'Rejected'),
            ('meetup_proposed', 'Meetup Proposed'),
            ('scheduled', 'Scheduled'),
            ('completed', 'Completed'),
        ],
        default='pending'
    )

    proposed_by = models.ForeignKey(
        CustomUser,
        null=True,
        blank=True,
        related_name='proposed_meetups',
        on_delete=models.SET_NULL
    )

    # optional at first; filled in when proposing meetup
    location = models.CharField(max_length=200, blank=True)
    meet_time = models.DateTimeField(null=True, blank=True)

    sender_confirmed_completion = models.BooleanField(default=False)
    receiver_confirmed_completion = models.BooleanField(default=False)

    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        ordering = ['-created']

    # save function
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(f"{self.sender.email}-{self.offered_item}")
            slug = base_slug
            offernumber = 1
            while Offer.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{offernumber}"
                offernumber += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.sender} offering {self.offered_item}"
