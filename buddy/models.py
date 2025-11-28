from django.db import models
from django.utils.text import slugify

class Contact(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
    ]
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    message = models.TextField()
    number_of_travelers = models.PositiveIntegerField(null=True, blank=True)
    preferred_destination = models.CharField(max_length=100, null=True, blank=True)
    travel_dates = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"{self.name} - {self.email}"

class Tour(models.Model):
    TOUR_TYPE_CHOICES = [
        ('international', 'International'),
        ('domestic', 'Domestic'),
    ]
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    image = models.ImageField(upload_to='tours/')
    tour_type = models.CharField(max_length=20, choices=TOUR_TYPE_CHOICES, default='international')
    short_description = models.TextField(blank=True, null=True, help_text="Short description for tour cards.")
    description = models.TextField(blank=True, null=True, help_text="Main description section.")
    itinerary_pdf = models.FileField(upload_to='itineraries/', blank=True, null=True, help_text="Upload a PDF itinerary.")
    inclusions = models.TextField(blank=True, null=True, help_text="Bulleted inclusions, one per line.")
    exclusions = models.TextField(blank=True, null=True, help_text="Bulleted exclusions, one per line.")
    other_details = models.TextField(blank=True, null=True, help_text="Other details, one per line or paragraph.")
    group_expectations = models.TextField(blank=True, null=True, help_text="What to expect from our group tours.")
    how_to_book = models.TextField(blank=True, null=True, help_text="How to book instructions.")
    duration = models.CharField(max_length=50, blank=True, null=True, help_text="e.g., 5 days")
    location = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., Paris, France")
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class WorkWithUs(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    image = models.ImageField(upload_to='workwithus/')
    short_description = models.TextField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

from django.db import models

from django.db import models

class TeamMember(models.Model):
    name = models.CharField(max_length=100,blank=True, null=True)
    role = models.CharField(max_length=100,blank=True, null=True)
    phone = models.CharField(max_length=20,blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    photo = models.ImageField(upload_to="team_photos/", blank=True, null=True)

    description = models.TextField(blank=True, null=True)

    skill1 = models.CharField(max_length=50, blank=True, null=True)
    skill2 = models.CharField(max_length=50, blank=True, null=True)

    instagram = models.URLField(blank=True, null=True)
    # twitter = models.URLField(blank=True, null=True)
    # website = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    message = models.TextField()
    rating = models.IntegerField(default=5)
    approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

