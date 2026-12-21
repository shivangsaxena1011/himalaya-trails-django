from pathlib import Path
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from tours.models import (
    Destination,
    Enquiry,
    ItineraryDay,
    SiteSettings,
    Tour,
    TourImage,
)

ASSETS_DIR = Path(__file__).resolve().parents[2] / "demo_assets"


def attach_webp(field, filename):
    if field:
        return
    asset_path = ASSETS_DIR / filename
    if asset_path.exists():
        field.save(filename, ContentFile(asset_path.read_bytes()), save=False)


class Command(BaseCommand):
    help = "Populate demo destinations, tours, itineraries, site settings, and sample enquiries."

    def handle(self, *args, **options):
        site = SiteSettings.get_solo()
        attach_webp(site.hero_image, "hero.webp")
        attach_webp(site.about_image, "about.webp")
        site.save()

        destinations_data = [
            {
                "slug": "annapurna-region",
                "name": "Annapurna Region",
                "country": "Nepal",
                "short_description": "Rhododendron forests, terraced hillsides, and high alpine amphitheatres.",
                "image": "dest-annapurna.webp",
                "is_featured": True,
            },
            {
                "slug": "everest-khumbu",
                "name": "Everest Khumbu",
                "country": "Nepal",
                "short_description": "Sherpa villages, suspension bridges, and views of Everest and Ama Dablam.",
                "image": "dest-everest.webp",
                "is_featured": True,
            },
            {
                "slug": "ladakh",
                "name": "Ladakh",
                "country": "India",
                "short_description": "High-altitude desert valleys, turquoise lakes, and cliffside monasteries.",
                "image": "dest-ladakh.webp",
                "is_featured": True,
            },
            {
                "slug": "paro-punakha",
                "name": "Paro & Punakha",
                "country": "Bhutan",
                "short_description": "Pine-clad ridges, riverside dzongs, and quiet Himalayan passes.",
                "image": "dest-bhutan.webp",
                "is_featured": True,
            },
        ]

        destinations = {}
        for item in destinations_data:
            dest, _ = Destination.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "country": item["country"],
                    "short_description": item["short_description"],
                    "is_featured": item["is_featured"],
                },
            )
            attach_webp(dest.image, item["image"])
            dest.save()
            destinations[item["slug"]] = dest

        tours_data = [
            {
                "slug": "annapurna-sanctuary-trek",
                "title": "Annapurna Sanctuary Trek",
                "destination": "annapurna-region",
                "summary": "Walk from Pokhara through bamboo gorges into a ring of 7,000-metre peaks.",
                "description": (
                    "Follow stone staircases past Gurung villages, hot springs, and alpine pastures "
                    "into the natural amphitheatre of Annapurna Base Camp. Designed with a steady "
                    "ascent profile and comfortable teahouse lodges along the trail."
                ),
                "price": 1180,
                "days": 10,
                "best_months": "March, April, May, October, November",
                "cover": "tour-1.webp",
                "gallery": [
                    ("dest-annapurna.webp", "Sunrise over the Annapurna massif"),
                    ("tour-4.webp", "High valley trail above Chhomrong"),
                ],
                "inclusions": (
                    "Licensed English-speaking mountain guide\n"
                    "ACAP & TIMS trekking permits\n"
                    "9 nights teahouse accommodation\n"
                    "All trail meals (breakfast, lunch, dinner)\n"
                    "Private road transfers from Pokhara"
                ),
                "is_popular": True,
                "itinerary": [
                    (1, "Drive Pokhara to Nayapul, trek to Tikhedhunga", "Meet your guide in Pokhara and follow the Modi Khola valley through terraced farmland to our first lodge."),
                    (2, "Climb to Ghorepani", "Ascend stone steps through oak and rhododendron woodland to reach the ridge-top village of Ghorepani."),
                    (3, "Poon Hill sunrise and trek to Tadapani", "Early morning climb to Poon Hill for first light on Dhaulagiri before descending through mossy forest."),
                    (4, "Trek to Chhomrong and Sinuwa", "Cross the Chhomrong Khola suspension bridge and climb steadily into the upper Modi gorge."),
                    (5, "Ascend to Deurali", "Pass bamboo groves and waterfalls as the valley narrows beneath steep rock walls."),
                    (6, "Reach Annapurna Base Camp (4,130m)", "Walk past Machapuchare Base Camp into the snow-rimmed Sanctuary for sunset on Annapurna South."),
                    (7, "Descend to Bamboo", "Watch sunrise light hit the surrounding peaks before retracing our steps to warmer elevations."),
                    (8, "Trek to Jhinu Danda Hot Springs", "Easy downhill walk with an afternoon soak in the riverside natural hot springs."),
                    (9, "Walk to Siwai and drive to Pokhara", "Short morning trail out to the roadhead followed by a scenic drive back to Lakeside Pokhara."),
                    (10, "Departure or Pokhara rest day", "Trip concludes after breakfast in Pokhara with onward transfer assistance."),
                ],
            },
            {
                "slug": "gokyo-lakes-and-renjo-la",
                "title": "Gokyo Lakes & Renjo La",
                "destination": "everest-khumbu",
                "summary": "Turquoise glacial lakes and panoramic Everest views away from the main highway.",
                "description": (
                    "A quieter Khumbu circuit linking Namche Bazaar with the emerald lakes of Gokyo "
                    "and the high Renjo La pass. Built with two dedicated acclimatisation days so "
                    "you feel strong at altitude."
                ),
                "price": 1950,
                "days": 14,
                "best_months": "March, April, October, November",
                "cover": "tour-2.webp",
                "gallery": [
                    ("dest-everest.webp", "Khumbu ridge line at dawn"),
                    ("tour-5.webp", "High alpine lakes below Cho Oyu"),
                ],
                "inclusions": (
                    "Kathmandu–Lukla return mountain flights\n"
                    "Sagarmatha National Park entry permits\n"
                    "13 nights mountain lodge stays\n"
                    "Lead Sherpa guide and porter support\n"
                    "Pulse oximeter daily health checks"
                ),
                "is_popular": True,
                "itinerary": [
                    (1, "Fly to Lukla, trek to Phakding", "Short morning flight into the Khumbu followed by an easy riverside walk along the Dudh Koshi."),
                    (2, "Climb to Namche Bazaar", "Cross the iconic Hillary Suspension Bridge and ascend through pine forest to Namche."),
                    (3, "Namche acclimatisation day", "Morning hike to Everest View Hotel and Khumjung village; afternoon bakery stop."),
                    (4, "Trek to Dole", "Leave the busy Everest trail and climb into the quiet Gokyo valley past yak pastures."),
                    (5, "Ascend to Machhermo", "Short, steady walk with sweeping views of Cho Oyu ahead."),
                    (6, "Reach Gokyo Village (4,790m)", "Pass the first two glacial lakes and settle beside Dudh Pokhari."),
                    (7, "Gokyo Ri sunrise and Fifth Lake", "Climb Gokyo Ri for a 360-degree panorama of Everest, Lhotse, Makalu, and Cho Oyu."),
                    (8, "Cross Renjo La Pass to Lungden", "Early start over the 5,360m pass with dramatic views down the Bhote Koshi valley."),
                    (9, "Descend to Thame", "Follow old Tibetan trade trails past stone mani walls to historic Thame monastery."),
                    (10, "Return to Namche Bazaar", "Gentle contour walk back into Namche for hot showers and fresh coffee."),
                    (11, "Trek to Lukla", "Final day on the trail descending through pine forests to Lukla."),
                    (12, "Fly back to Kathmandu", "Morning flight to Kathmandu and transfer to your hotel."),
                ],
            },
            {
                "slug": "ladakh-monastery-and-pangong-loop",
                "title": "Ladakh Monastery & Pangong Loop",
                "destination": "ladakh",
                "summary": "Explore Leh's ancient gompas, Nubra sand dunes, and high-altitude Pangong Tso.",
                "description": (
                    "An overland cultural and mountain journey across Ladakh's dramatic passes. "
                    "Ideal for travellers who want high-Himalayan scenery and Tibetan Buddhist heritage "
                    "without multi-week camping."
                ),
                "price": 1340,
                "days": 7,
                "best_months": "May, June, July, August, September",
                "cover": "tour-3.webp",
                "gallery": [
                    ("dest-ladakh.webp", "Cliffside monastery above the Indus valley"),
                    ("tour-5.webp", "High mountain pass vistas"),
                ],
                "inclusions": (
                    "Private 4x4 SUV with experienced mountain driver\n"
                    "Inner Line Permits for Nubra & Pangong\n"
                    "6 nights boutique guesthouse & eco-camp stays\n"
                    "Daily breakfast and dinner\n"
                    "Leh airport pickup and drop-off"
                ),
                "is_popular": True,
                "itinerary": [
                    (1, "Arrive in Leh and rest for acclimatisation", "Airport transfer to your heritage guesthouse in Leh with a quiet afternoon to adjust to 3,500m."),
                    (2, "Indus Valley monasteries", "Visit Thiksey, Hemis, and Shey Palace with a local cultural guide."),
                    (3, "Drive over Khardung La to Nubra Valley", "Cross one of the world's highest motorable passes into the green Shyok river valley."),
                    (4, "Diskit Monastery and Hunder dunes", "Morning prayers at Diskit followed by a walk among the silver sand dunes."),
                    (5, "Shyok route to Pangong Tso", "Follow the dramatic Shyok river gorge to the shifting blue waters of Pangong Lake."),
                    (6, "Return to Leh via Chang La", "Sunrise by the lake before crossing Chang La pass back to Leh."),
                    (7, "Departure from Leh", "Morning transfer to Leh Kushok Bakula Rimpochee Airport."),
                ],
            },
            {
                "slug": "langtang-valley-teahouse-trek",
                "title": "Langtang Valley Teahouse Trek",
                "destination": "annapurna-region",
                "summary": "Accessible Himalayan valley north of Kathmandu with Tamang villages and cheese dairies.",
                "description": (
                    "Just a day's drive from Kathmandu, Langtang offers big-mountain views without "
                    "domestic flights. Walk through bamboo and hemlock forests up to Kyanjin Gompa "
                    "and climb Tserko Ri for sweeping glacier views."
                ),
                "price": 780,
                "days": 7,
                "best_months": "March, April, May, October, November, December",
                "cover": "tour-4.webp",
                "gallery": [
                    ("tour-1.webp", "Trail through upper Langtang"),
                    ("hero.webp", "Morning light on the snowline"),
                ],
                "inclusions": (
                    "Langtang National Park permit & TIMS card\n"
                    "Private jeep transfers Kathmandu–Syabrubesi\n"
                    "6 nights teahouse accommodation\n"
                    "Certified guide and all trail meals"
                ),
                "is_popular": True,
                "itinerary": [
                    (1, "Drive Kathmandu to Syabrubesi", "Scenic hill-road journey north toward the Tibetan border."),
                    (2, "Trek to Lama Hotel", "Follow the Langtang Khola through forested gorges and suspension bridges."),
                    (3, "Ascend to Langtang Village", "Emerge above the treeline with views of Langtang Lirung."),
                    (4, "Short walk to Kyanjin Gompa", "Visit the historic yak cheese factory and monastery."),
                    (5, "Kyanjin Ri viewpoint and rest", "Hike Kyanjin Ri (4,773m) for panoramic glacier vistas."),
                    (6, "Descend to Lama Hotel", "Retrace the valley trail down through pine and rhododendron."),
                    (7, "Walk to Syabrubesi and drive to Kathmandu", "Return transfer to Kathmandu arriving by evening."),
                ],
            },
            {
                "slug": "bhutan-cultural-and-tigers-nest",
                "title": "Bhutan Cultural & Tiger's Nest",
                "destination": "paro-punakha",
                "summary": "Punakha's riverside fortress, Dochula Pass prayer flags, and Paro Taktsang.",
                "description": (
                    "A balanced introduction to Bhutan's western valleys combining gentle day hikes, "
                    "traditional farmhouse lunches, and a guided climb to Paro Taktsang monastery."
                ),
                "price": 2150,
                "days": 6,
                "best_months": "March, April, May, September, October, November",
                "cover": "dest-bhutan.webp",
                "gallery": [
                    ("tour-3.webp", "Prayer flags along the high pass"),
                    ("about.webp", "Forest trail leading to Taktsang"),
                ],
                "inclusions": (
                    "Bhutan Sustainable Development Fee (SDF)\n"
                    "Licensed Bhutanese cultural guide & private vehicle\n"
                    "5 nights 3-star heritage hotels\n"
                    "All meals and monument entry fees"
                ),
                "is_popular": True,
                "itinerary": [
                    (1, "Arrive in Paro, drive to Thimphu", "Scenic valley drive along the Paro and Wang Chhu rivers."),
                    (2, "Thimphu sights and Kuensel Phodrang", "Explore the Folk Heritage Museum, weekend market, and giant Buddha viewpoint."),
                    (3, "Cross Dochula Pass to Punakha", "Stop at the 108 chortens before descending into warm Punakha valley."),
                    (4, "Punakha Dzong and suspension bridge", "Walk through rice paddies to Chimi Lhakhang and tour Punakha Dzong."),
                    (5, "Hike to Paro Taktsang (Tiger's Nest)", "Morning ascent through blue pine forest to Bhutan's cliffside icon."),
                    (6, "Depart Paro", "Morning transfer to Paro International Airport."),
                ],
            },
            {
                "slug": "poon-hill-short-escape",
                "title": "Poon Hill Short Escape",
                "destination": "annapurna-region",
                "summary": "A 4-day introductory Himalayan trek with big-peak sunrises and cosy lodges.",
                "description": (
                    "Perfect if you are short on time or trying your first Himalayan trek. Stay in "
                    "welcoming village lodges and catch sunrise over Annapurna and Dhaulagiri from "
                    "Poon Hill."
                ),
                "price": 680,
                "days": 4,
                "best_months": "February, March, April, October, November, December",
                "cover": "tour-5.webp",
                "gallery": [
                    ("dest-annapurna.webp", "Annapurna South at dawn"),
                    ("tour-1.webp", "Terraced foothills near Ulleri"),
                ],
                "inclusions": (
                    "ACAP & TIMS permits\n"
                    "3 nights mountain lodge accommodation\n"
                    "Experienced guide and all meals on trail\n"
                    "Pokhara hotel pickup and drop-off"
                ),
                "is_popular": False,
                "itinerary": [
                    (1, "Pokhara to Ulleri", "Drive to Nayapul and climb steadily to the Magar village of Ulleri."),
                    (2, "Trek to Ghorepani", "Walk through blooming rhododendron forests to Ghorepani."),
                    (3, "Poon Hill sunrise and trek to Ghandruk", "Early ridge climb for sunrise views, then descend to stone-roofed Ghandruk."),
                    (4, "Walk out and drive to Pokhara", "Descend to Kimche and drive back to Pokhara by mid-afternoon."),
                ],
            },
        ]

        for item in tours_data:
            tour, _ = Tour.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "title": item["title"],
                    "destination": destinations[item["destination"]],
                    "summary": item["summary"],
                    "description": item["description"],
                    "price": item["price"],
                    "days": item["days"],
                    "best_months": item["best_months"],
                    "inclusions": item["inclusions"],
                    "is_popular": item["is_popular"],
                    "is_active": True,
                },
            )
            attach_webp(tour.cover, item["cover"])
            tour.save()

            for day_num, day_title, day_text in item["itinerary"]:
                ItineraryDay.objects.update_or_create(
                    tour=tour,
                    day=day_num,
                    defaults={"title": day_title, "text": day_text},
                )

            if not tour.images.exists():
                for idx, (img_name, caption) in enumerate(item["gallery"], start=1):
                    ti = TourImage(tour=tour, caption=caption, order=idx)
                    attach_webp(ti.image, img_name)
                    ti.save()

        if not Enquiry.objects.exists():
            first_tour = Tour.objects.first()
            Enquiry.objects.create(
                tour=first_tour,
                name="Marcus Lindqvist",
                email="marcus@example.com",
                phone="+46 70 123 4567",
                travel_month="October",
                guests=2,
                message="Interested in private departure dates in mid-October.",
                status=Enquiry.STATUS_NEW,
            )
            Enquiry.objects.create(
                tour=None,
                name="Priya Nair",
                email="priya@example.com",
                travel_month="April",
                guests=4,
                message="Looking for a custom 8-day family itinerary in Nepal.",
                status=Enquiry.STATUS_CONTACTED,
            )

        self.stdout.write(self.style.SUCCESS("Demo data seeded successfully."))
