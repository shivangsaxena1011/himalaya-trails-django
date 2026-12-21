from django.contrib import admin

from .models import Destination, Enquiry, ItineraryDay, SiteSettings, Tour, TourImage


class ItineraryDayInline(admin.TabularInline):
    model = ItineraryDay
    extra = 1
    ordering = ["day"]


class TourImageInline(admin.TabularInline):
    model = TourImage
    extra = 1
    ordering = ["order"]


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "is_featured")
    list_filter = ("country", "is_featured")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "country")


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ("title", "destination", "days", "price", "is_popular", "is_active")
    list_filter = ("destination", "is_popular", "is_active")
    search_fields = ("title", "summary", "description")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ItineraryDayInline, TourImageInline]


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "tour", "travel_month", "guests", "status", "created_at")
    list_filter = ("status", "tour", "created_at")
    list_editable = ("status",)
    search_fields = ("name", "email", "message")
    readonly_fields = ("created_at",)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Brand", {"fields": ("brand_name", "tagline", "logo", "favicon", "footer_text")}),
        ("Home Hero", {"fields": ("hero_title", "hero_subtitle", "hero_image")}),
        (
            "Why Travel With Us",
            {
                "fields": (
                    ("why_1_title", "why_1_text"),
                    ("why_2_title", "why_2_text"),
                    ("why_3_title", "why_3_text"),
                )
            },
        ),
        (
            "Traveller Reviews",
            {
                "fields": (
                    ("review_1_author", "review_1_trip", "review_1_quote"),
                    ("review_2_author", "review_2_trip", "review_2_quote"),
                    ("review_3_author", "review_3_trip", "review_3_quote"),
                )
            },
        ),
        ("About Page", {"fields": ("about_title", "about_subtitle", "about_body", "about_image")}),
        (
            "Contact Details",
            {"fields": ("contact_email", "contact_phone", "contact_address", "office_hours")},
        ),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
