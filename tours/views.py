from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EnquiryForm
from .models import MONTH_CHOICES, Destination, SiteSettings, Tour


def home(request):
    popular_tours = (
        Tour.objects.filter(is_active=True, is_popular=True)
        .select_related("destination")[:6]
    )
    if not popular_tours:
        popular_tours = Tour.objects.filter(is_active=True).select_related("destination")[:6]

    destinations = Destination.objects.filter(is_featured=True)[:4]
    site = SiteSettings.get_solo()

    context = {
        "popular_tours": popular_tours,
        "destinations": destinations,
        "months": [m[0] for m in MONTH_CHOICES],
        "why_items": [
            {"title": site.why_1_title, "text": site.why_1_text},
            {"title": site.why_2_title, "text": site.why_2_text},
            {"title": site.why_3_title, "text": site.why_3_text},
        ],
        "reviews": [
            {
                "quote": site.review_1_quote,
                "author": site.review_1_author,
                "trip": site.review_1_trip,
            },
            {
                "quote": site.review_2_quote,
                "author": site.review_2_author,
                "trip": site.review_2_trip,
            },
            {
                "quote": site.review_3_quote,
                "author": site.review_3_author,
                "trip": site.review_3_trip,
            },
        ],
    }
    return render(request, "home.html", context)


def tour_list(request):
    tours = Tour.objects.filter(is_active=True).select_related("destination")

    selected_destination = request.GET.get("destination", "").strip()
    selected_month = request.GET.get("month", "").strip()
    selected_days = request.GET.get("days", "").strip()
    selected_price = request.GET.get("price", "").strip()

    if selected_destination:
        tours = tours.filter(destination__slug=selected_destination)

    if selected_month:
        tours = tours.filter(best_months__icontains=selected_month)

    if selected_days == "short":
        tours = tours.filter(days__lte=5)
    elif selected_days == "medium":
        tours = tours.filter(days__gte=6, days__lte=10)
    elif selected_days == "long":
        tours = tours.filter(days__gte=11)

    if selected_price == "budget":
        tours = tours.filter(price__lte=1000)
    elif selected_price == "mid":
        tours = tours.filter(price__gt=1000, price__lte=1800)
    elif selected_price == "premium":
        tours = tours.filter(price__gt=1800)

    context = {
        "tours": tours,
        "destinations": Destination.objects.all(),
        "months": [m[0] for m in MONTH_CHOICES],
        "selected_destination": selected_destination,
        "selected_month": selected_month,
        "selected_days": selected_days,
        "selected_price": selected_price,
    }
    return render(request, "tour_list.html", context)


def tour_detail(request, slug):
    tour = get_object_or_404(
        Tour.objects.select_related("destination").prefetch_related("itinerary_days", "images"),
        slug=slug,
        is_active=True,
    )

    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.tour = tour
            enquiry.save()
            messages.success(
                request,
                "Thank you! Your booking enquiry has been received and our team will reply shortly.",
            )
            return redirect("tours:tour_detail", slug=tour.slug)
    else:
        form = EnquiryForm()

    context = {
        "tour": tour,
        "itinerary_days": tour.itinerary_days.all(),
        "gallery": tour.images.all(),
        "inclusions": tour.inclusion_lines(),
        "form": form,
    }
    return render(request, "tour_detail.html", context)


def about(request):
    context = {
        "tour_count": Tour.objects.filter(is_active=True).count(),
        "destination_count": Destination.objects.count(),
    }
    return render(request, "about.html", context)


def contact(request):
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thanks for reaching out! We have logged your message and will get back to you soon.",
            )
            return redirect("tours:contact")
    else:
        form = EnquiryForm()

    return render(request, "contact.html", {"form": form})


def custom_404(request, exception=None):
    return render(request, "404.html", status=404)
