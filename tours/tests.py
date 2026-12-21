import re
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Destination, Enquiry, ItineraryDay, SiteSettings, Tour


class SitePagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.site = SiteSettings.get_solo()
        cls.nepal = Destination.objects.create(
            name="Annapurna Region",
            slug="annapurna-region",
            country="Nepal",
        )
        cls.ladakh = Destination.objects.create(
            name="Ladakh",
            slug="ladakh",
            country="India",
        )
        cls.tour_short = Tour.objects.create(
            title="Poon Hill Escape",
            slug="poon-hill-escape",
            destination=cls.nepal,
            summary="Short Himalayan sunrise trek.",
            description="Detailed trek overview.",
            price=700,
            days=4,
            best_months="March, April, October",
            inclusions="Guide\nPermits",
            is_popular=True,
        )
        ItineraryDay.objects.create(
            tour=cls.tour_short,
            day=1,
            title="Pokhara to Ulleri",
            text="Drive to Nayapul and ascend to Ulleri.",
        )
        cls.tour_long = Tour.objects.create(
            title="Ladakh Pass Circuit",
            slug="ladakh-pass-circuit",
            destination=cls.ladakh,
            summary="High passes and monasteries.",
            description="Overland Ladakh route.",
            price=1950,
            days=12,
            best_months="July, August",
            is_popular=False,
        )

    def assertSingleH1AndMeta(self, response):
        html = response.content.decode("utf-8")
        h1_matches = re.findall(r"<h1\b", html)
        self.assertEqual(len(h1_matches), 1, "Each page must have exactly one <h1>")
        self.assertIn("<title>", html)
        self.assertIn('<meta name="description"', html)

    def test_all_main_pages_render(self):
        urls = [
            reverse("tours:home"),
            reverse("tours:tour_list"),
            reverse("tours:tour_detail", kwargs={"slug": self.tour_short.slug}),
            reverse("tours:about"),
            reverse("tours:contact"),
        ]
        for url in urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200)
            self.assertSingleH1AndMeta(resp)

    def test_custom_404_renders(self):
        resp = self.client.get("/this-page-does-not-exist/")
        self.assertEqual(resp.status_code, 404)
        self.assertSingleH1AndMeta(resp)

    def test_tour_list_filters(self):
        url = reverse("tours:tour_list")

        resp = self.client.get(url, {"destination": "ladakh"})
        self.assertContains(resp, "Ladakh Pass Circuit")
        self.assertNotContains(resp, "Poon Hill Escape")

        resp = self.client.get(url, {"days": "short"})
        self.assertContains(resp, "Poon Hill Escape")
        self.assertNotContains(resp, "Ladakh Pass Circuit")

        resp = self.client.get(url, {"price": "premium"})
        self.assertContains(resp, "Ladakh Pass Circuit")
        self.assertNotContains(resp, "Poon Hill Escape")

        resp = self.client.get(url, {"month": "March"})
        self.assertContains(resp, "Poon Hill Escape")
        self.assertNotContains(resp, "Ladakh Pass Circuit")

    def test_tour_detail_enquiry_submission(self):
        url = reverse("tours:tour_detail", kwargs={"slug": self.tour_short.slug})
        resp = self.client.post(
            url,
            {
                "name": "Asha Gurung",
                "email": "asha@example.com",
                "phone": "+977 9800000000",
                "travel_month": "October",
                "guests": 3,
                "message": "Looking for mid-October dates.",
            },
        )
        self.assertRedirects(resp, url)
        self.assertEqual(Enquiry.objects.count(), 1)
        enquiry = Enquiry.objects.first()
        self.assertEqual(enquiry.tour, self.tour_short)
        self.assertEqual(enquiry.status, Enquiry.STATUS_NEW)

    def test_enquiry_validation_rejects_invalid_guests(self):
        url = reverse("tours:contact")
        resp = self.client.post(
            url,
            {
                "name": "Test User",
                "email": "not-an-email",
                "guests": 99,
                "message": "Hello",
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)

    def test_seed_demo_is_idempotent(self):
        call_command("seed_demo")
        count_first = Tour.objects.count()
        call_command("seed_demo")
        self.assertEqual(Tour.objects.count(), count_first)
        self.assertGreaterEqual(count_first, 6)
