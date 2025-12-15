from django.db import models
from django.utils.text import slugify
from django.conf import settings


class Listing(models.Model):
    CATEGORY_CLOTHING = "CLOTHING"
    CATEGORY_SNACKS = "FOOD"
    CATEGORY_DORM_ITEMS = "DORM ITEMS"
    CATEGORY_ELECTRONICS = "ELECTRONICS"
    CATEGORY_BOOKS = "BOOKS"
    CATEGORY_SPORTS_FITNESS = "SPORTS FITNESS"
    CATEGORY_PERSONAL_CARE = "PERSONAL CARE"
    CATEGORY_OTHER = "OTHER"

    CATEGORY_CHOICES = [
        (CATEGORY_CLOTHING, "Clothing"),
        (CATEGORY_SNACKS, "Food"),
        (CATEGORY_DORM_ITEMS, "Dorm Items"),
        (CATEGORY_ELECTRONICS, "Electronics"),
        (CATEGORY_BOOKS, "Books & Textbooks"),
        (CATEGORY_SPORTS_FITNESS, "Sports & Fitness"),
        (CATEGORY_PERSONAL_CARE, "Personal Care"),
        (CATEGORY_OTHER, "Other"),
    ]

    CONDITION_BRAND_NEW = "BRAND NEW"
    CONDITION_LIKE_NEW = "LIKE NEW"
    CONDITION_GOOD = "GOOD"
    CONDITION_FAIR = "FAIR"
    CONDITION_POOR = "POOR"

    CONDITION_CHOICES = [
        (CONDITION_BRAND_NEW, "Brand New"),
        (CONDITION_LIKE_NEW, "Like New"),
        (CONDITION_GOOD, "Good"),
        (CONDITION_FAIR, "Fair"),
        (CONDITION_POOR, "Poor"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default=CATEGORY_OTHER)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default=CONDITION_BRAND_NEW)
    desired_items = models.TextField()
    image = models.ImageField(upload_to='listing_images/', null=True, blank=True)
    posted = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            # ensure unique slug
            while Listing.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-posted', '-updated']

    def __str__(self) -> str:
        return self.title
