from django.db import models
from django.urls import reverse
from django.utils.text import slugify


MONTH_CHOICES = [
    ("January", "January"),
    ("February", "February"),
    ("March", "March"),
    ("April", "April"),
    ("May", "May"),
    ("June", "June"),
    ("July", "July"),
    ("August", "August"),
    ("September", "September"),
    ("October", "October"),
    ("November", "November"),
    ("December", "December"),
]


class Destination(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    country = models.CharField(max_length=80, default="Nepal")
    short_description = models.CharField(max_length=240, blank=True)
    image = models.ImageField(upload_to="destinations/", blank=True, null=True)
    is_featured = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Tour(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    destination = models.ForeignKey(
        Destination, on_delete=models.CASCADE, related_name="tours"
    )
    summary = models.CharField(max_length=260)
    description = models.TextField()
    price = models.PositiveIntegerField(help_text="Price per person in USD")
    days = models.PositiveSmallIntegerField()
    best_months = models.CharField(
        max_length=200,
        default="March, April, May, October, November",
        help_text="Comma-separated months, e.g. March, April, October",
    )
    cover = models.ImageField(upload_to="tours/covers/", blank=True, null=True)
    inclusions = models.TextField(
        blank=True,
        help_text="One inclusion per line",
    )
    is_popular = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_popular", "price", "title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("tours:tour_detail", kwargs={"slug": self.slug})

    def inclusion_lines(self):
        return [line.strip() for line in self.inclusions.splitlines() if line.strip()]

    def __str__(self):
        return self.title


class ItineraryDay(models.Model):
    tour = models.ForeignKey(
        Tour, on_delete=models.CASCADE, related_name="itinerary_days"
    )
    day = models.PositiveSmallIntegerField()
    title = models.CharField(max_length=180)
    text = models.TextField()

    class Meta:
        ordering = ["day"]
        unique_together = ("tour", "day")

    def __str__(self):
        return f"{self.tour.title} - Day {self.day}"


class TourImage(models.Model):
    tour = models.ForeignKey(
        Tour, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="tours/gallery/")
    caption = models.CharField(max_length=160, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.caption or f"Photo for {self.tour.title}"


class Enquiry(models.Model):
    STATUS_NEW = "new"
    STATUS_CONTACTED = "contacted"
    STATUS_BOOKED = "booked"
    STATUS_CLOSED = "closed"

    STATUS_CHOICES = [
        (STATUS_NEW, "New"),
        (STATUS_CONTACTED, "Contacted"),
        (STATUS_BOOKED, "Booked"),
        (STATUS_CLOSED, "Closed"),
    ]

    tour = models.ForeignKey(
        Tour,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="enquiries",
    )
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    travel_month = models.CharField(max_length=40, blank=True)
    guests = models.PositiveSmallIntegerField(default=2)
    message = models.TextField()
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Enquiries"
        ordering = ["-created_at"]

    def __str__(self):
        target = self.tour.title if self.tour else "General Enquiry"
        return f"{self.name} ({target})"


class SiteSettings(models.Model):
    brand_name = models.CharField(max_length=100, default="Himalaya Trails")
    tagline = models.CharField(
        max_length=180,
        default="Small-group treks and cultural journeys across the high peaks.",
    )
    logo = models.ImageField(upload_to="site/", blank=True, null=True)
    favicon = models.ImageField(upload_to="site/", blank=True, null=True)

    hero_title = models.CharField(
        max_length=160, default="Walk the High Passes with Local Guides"
    )
    hero_subtitle = models.CharField(
        max_length=260,
        default="Handcrafted mountain itineraries across Nepal, Ladakh, and Bhutan with transparent pricing and seasoned trail leaders.",
    )
    hero_image = models.ImageField(upload_to="site/", blank=True, null=True)

    why_1_title = models.CharField(max_length=100, default="Local Mountain Leaders")
    why_1_text = models.CharField(
        max_length=220,
        default="Every departure is led by certified guides raised in the valleys we walk through.",
    )
    why_2_title = models.CharField(max_length=100, default="Small Groups Only")
    why_2_text = models.CharField(
        max_length=220,
        default="Capped at 10 travellers so pacing stays flexible and teahouse stays feel personal.",
    )
    why_3_title = models.CharField(max_length=100, default="Clear Day-by-Day Plans")
    why_3_text = models.CharField(
        max_length=220,
        default="No surprise add-ons—permits, mountain lodges, and acclimatisation days are mapped upfront.",
    )

    review_1_quote = models.TextField(
        default="Our guide paced the Annapurna ascent thoughtfully and knew every lodge owner by name. Everything ran like clockwork."
    )
    review_1_author = models.CharField(max_length=80, default="Clara Jensen")
    review_1_trip = models.CharField(max_length=100, default="Annapurna Sanctuary")

    review_2_quote = models.TextField(
        default="From airport pickup in Leh to crossing Khardung La, the logistics were effortless and the views unforgettable."
    )
    review_2_author = models.CharField(max_length=80, default="Rohan Mehta")
    review_2_trip = models.CharField(max_length=100, default="Ladakh Monastery Loop")

    review_3_quote = models.TextField(
        default="Honest advice before booking and genuine care on the trail. Easily the best mountain trip we have taken."
    )
    review_3_author = models.CharField(max_length=80, default="Hannah Brooks")
    review_3_trip = models.CharField(max_length=100, default="Langtang Valley Trek")

    about_title = models.CharField(
        max_length=140, default="Built by Trail Guides, Not Desk Brokers"
    )
    about_subtitle = models.CharField(
        max_length=240,
        default="Independent mountain travel rooted in fair porter wages, slow acclimatisation, and quiet trails.",
    )
    about_body = models.TextField(
        default="We started running small-group treks out of Kathmandu in 2016 with three guides and a single teahouse route. Today we design unhurried journeys across Nepal, Ladakh, Sikkim, and Bhutan while keeping every itinerary grounded in local knowledge."
    )
    about_image = models.ImageField(upload_to="site/", blank=True, null=True)

    contact_email = models.EmailField(default="hello@himalayatrails.example")
    contact_phone = models.CharField(max_length=40, default="+977 1 555 0148")
    contact_address = models.CharField(
        max_length=200, default="Thamel Marg 24, Kathmandu 44600, Nepal"
    )
    office_hours = models.CharField(
        max_length=120, default="Mon–Sat, 9:00 AM – 6:00 PM NPT"
    )

    footer_text = models.CharField(
        max_length=200,
        default="Crafted for independent mountain travel operators.",
    )

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.brand_name

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
