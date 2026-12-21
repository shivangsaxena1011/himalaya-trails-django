# Himalaya Trails — Django Travel Agency Template

A Django 5 and Tailwind CSS travel agency website template featuring tour packages, query-parameter filtering, day-by-day itineraries, photo galleries, and database-backed booking enquiries. Everything from brand copy and imagery to contact details can be rebranded from Django Admin and a single theme CSS file.

## Features

- **Admin-Driven Rebranding**: Update brand name, logo, favicon, hero banner, "Why Us" highlights, traveller reviews, About story, and contact details directly in Django Admin (`SiteSettings`).
- **Single-File Theme**: Edit `static/css/theme.css` to change all brand colours and Google/system fonts without modifying HTML templates.
- **Query-Parameter Tour Filtering**: Filter tours on `/tours/` by destination, travel month, trip duration, and price range in the Django view.
- **Day-by-Day Itinerary Accordion**: Expandable itinerary days on each tour detail page powered by accessible vanilla JavaScript.
- **Booking & Contact Enquiries**: CSRF-protected forms with server-side validation, flash success messages, and status tracking (`New`, `Contacted`, `Booked`, `Closed`) in Django Admin.
- **Demo Seeder (`seed_demo`)**: Populates all pages with realistic Himalayan tours, itineraries, and compressed WebP stock photos.
- **Production Ready**: Configured with `django-environ`, WhiteNoise static compression, Gunicorn, PostgreSQL (`DATABASE_URL`), and optional Cloudinary media storage (`CLOUDINARY_URL`).

## Pages

- `/` — Home page with hero search (destination + month), popular tours, featured regions, Why Us, and traveller reviews
- `/tours/` — Filterable tour catalogue (`destination`, `month`, `days`, `price`)
- `/tours/<slug>/` — Tour detail with overview, gallery switcher, day-by-day itinerary accordion, inclusions, and booking enquiry form
- `/about/` — Company story and stats
- `/contact/` — Contact details and general enquiry form
- Custom `404.html` error page

## Quick Start

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

To access Django Admin at `/admin/`, create a superuser:

```bash
python manage.py createsuperuser
```

## How to Rebrand

1. **Text, Images & Contact Info**: Log in to `/admin/`, open **Site Settings**, and update the Brand, Home Hero, Why Travel With Us, Traveller Reviews, About Page, and Contact Details sections.
2. **Destinations & Tours**: Add or edit `Destination`, `Tour`, `ItineraryDay`, and `TourImage` records in Django Admin.
3. **Colours & Fonts**: Open `static/css/theme.css` and update the CSS custom properties under `:root` (`--brand-primary`, `--brand-primary-dark`, `--brand-accent`, `--brand-bg`, `--brand-surface`, `--brand-ink`, `--brand-muted`, `--brand-border`, `--brand-font-heading`, `--brand-font-body`).

## Deployment (Render + Neon PostgreSQL + Cloudinary)

1. Create a free PostgreSQL database on [Neon](https://neon.tech/) and copy the `DATABASE_URL` connection string.
2. Create a free [Cloudinary](https://cloudinary.com/) account and copy your `CLOUDINARY_URL`.
3. Push this repository to GitHub and create a new Web Service on [Render](https://render.com/) (or use `render.yaml`).
4. Set environment variables on Render:
   - `SECRET_KEY` (generated)
   - `DEBUG=False`
   - `ALLOWED_HOSTS=.onrender.com`
   - `DATABASE_URL` (your Neon connection string)
   - `CLOUDINARY_URL` (your Cloudinary URL)
5. Render's `./build.sh` automatically runs `collectstatic`, `migrate`, and `seed_demo` on deploy.

## Image Credits

All demo images are free stock photographs from [Unsplash](https://unsplash.com/), converted to WebP for fast loading:

- `hero.webp` — Photo by [Daniel Leone](https://unsplash.com/photos/483728642387-6c3bdd6c93e5) on Unsplash
- `dest-annapurna.webp` — Photo by [Daniel Leone](https://unsplash.com/photos/485470733090-0aae1788d5af) on Unsplash
- `dest-everest.webp` — Photo by [Kalen Emsley](https://unsplash.com/photos/464822759023-fed622ff2c3b) on Unsplash
- `tour-1.webp` — Photo by [Rohit Tandon](https://unsplash.com/photos/454496522488-7a8e488e8606) on Unsplash
- `about.webp`, `dest-ladakh.webp`, `dest-bhutan.webp`, `tour-2.webp`, `tour-3.webp`, `tour-4.webp`, `tour-5.webp` — Free stock photos via [Unsplash](https://unsplash.com/)
