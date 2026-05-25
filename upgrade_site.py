# -*- coding: utf-8 -*-
"""Apply premium redesign: external CSS/JS + service page sections."""
import re
from pathlib import Path

ROOT = Path(__file__).parent

MAIN_PAGES = ["index.html", "services.html", "contact.html"]

SERVICE_PAGES = {
    "bedroom-cleaning.html": {
        "title": "Bedroom Cleaning | CleanCo Chennai",
        "desc": "Professional bedroom cleaning in Chennai — mattresses, furniture, wardrobes, and full-room deep cleaning by verified pros.",
        "img": "images/Bedroom.png",
        "name": "Bedroom Cleaning",
        "overview": "Professional bedroom cleaning covering mattresses, furniture, wardrobes, and every surface — using eco-safe products and trained, verified professionals across Chennai.",
        "before": "Dusty mattress & cluttered surfaces",
        "after": "Fresh, sanitised sleep space",
    },
    "livingroom-cleaning.html": {
        "title": "Living Room Cleaning | CleanCo Chennai",
        "desc": "Expert sofa, upholstery, and living room cleaning in Chennai. Steam cleaning, stain removal, and allergen-free results.",
        "img": "images/Livingroom.png",
        "name": "Living Room Cleaning",
        "overview": "Deep sofa, upholstery, and living-area cleaning with steam and fabric-safe treatments — restore comfort and eliminate allergens.",
        "before": "Stained upholstery & dull floors",
        "after": "Spotless, inviting living room",
    },
    "bathroom-cleaning.html": {
        "title": "Bathroom Cleaning | CleanCo Chennai",
        "desc": "Hospital-grade bathroom sanitization in Chennai. Descaling, grout cleaning, and complete fixture restoration.",
        "img": "images/Bathroom.png",
        "name": "Bathroom Cleaning",
        "overview": "Hospital-grade bathroom sanitization including descaling, grout scrubbing, fixture polishing, and anti-mould treatment.",
        "before": "Limescale & grout stains",
        "after": "Disinfected, gleaming bathroom",
    },
    "kitchen-cleaning.html": {
        "title": "Kitchen Cleaning | CleanCo Chennai",
        "desc": "Complete kitchen detailing in Chennai — degreasing, chimney cleaning, cabinets, and appliance surfaces.",
        "img": "images/kichen.png",
        "name": "Kitchen Cleaning",
        "overview": "Complete kitchen detailing — degreasing chimneys, cabinets, countertops, tiles, and appliances with food-safe, professional-grade cleaners.",
        "before": "Grease buildup & grimy surfaces",
        "after": "Hygienic, restaurant-grade clean",
    },
    "balcony-cleaning.html": {
        "title": "Balcony Cleaning | CleanCo Chennai",
        "desc": "Balcony and terrace cleaning in Chennai. Pressure wash, anti-moss treatment, and grill scrubbing.",
        "img": "images/Balcony.png",
        "name": "Balcony Cleaning",
        "overview": "Outdoor balcony and terrace cleaning with pressure wash, grill scrubbing, and anti-moss treatment — ideal for Chennai's climate.",
        "before": "Bird droppings & moss growth",
        "after": "Clean, usable outdoor space",
    },
    "wardrobe-cleaning.html": {
        "title": "Wardrobe Cleaning | CleanCo Chennai",
        "desc": "Wardrobe deep cleaning in Chennai. Interior sanitization, anti-fungal treatment, and organisation support.",
        "img": "images/Wardrobe.png",
        "name": "Wardrobe Cleaning",
        "overview": "Interior wardrobe deep clean, anti-fungal treatment, and organisation support — protect clothes and eliminate musty odours.",
        "before": "Dusty shelves & musty smell",
        "after": "Fresh, organised wardrobe",
    },
}

BENEFITS = """
<section class="benefits-section" aria-labelledby="benefits-heading">
  <div class="section">
    <h2 class="section-title" id="benefits-heading">Why Choose CleanCo</h2>
    <p class="section-sub">Premium care, transparent pricing, guaranteed satisfaction</p>
  </div>
  <div class="benefits-grid">
    <div class="benefit-card"><div class="benefit-icon">✓</div><div class="benefit-title">Verified Pros</div><p class="benefit-desc">Background-checked, trained specialists</p></div>
    <div class="benefit-card"><div class="benefit-icon">🌿</div><div class="benefit-title">Eco-Safe Products</div><p class="benefit-desc">Non-toxic, family & pet friendly</p></div>
    <div class="benefit-card"><div class="benefit-icon">💰</div><div class="benefit-title">Upfront Pricing</div><p class="benefit-desc">No hidden fees — quote before we start</p></div>
    <div class="benefit-card"><div class="benefit-icon">🔄</div><div class="benefit-title">Free Re-clean</div><p class="benefit-desc">Not satisfied? We return within 24 hours</p></div>
  </div>
</section>
"""

BOOKING_CTA = """
<section class="booking-cta" aria-labelledby="book-heading">
  <h3 id="book-heading">Ready to Book?</h3>
  <p>Schedule your service in under 60 seconds. Same-day slots available across Chennai.</p>
  <div class="booking-cta-actions">
    <a href="contact.html" class="btn-book">Book Now →</a>
    <a href="https://wa.me/919876543210" target="_blank" rel="noopener noreferrer" class="btn-wa">WhatsApp Us</a>
  </div>
</section>
"""


def externalize_main_page(path: Path, extra_script: str = ""):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"<style>.*?</style>\s*", "", text, flags=re.S)
    text = re.sub(r"<script>.*?</script>\s*(?=</body>)", "", text, flags=re.S)
    if 'href="css/main.css"' not in text:
        text = text.replace(
            '<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display',
            '<link rel="stylesheet" href="css/main.css">\n  <link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display',
            1,
        )
    scripts = '<script src="js/main.js" defer></script>\n'
    if extra_script:
        scripts += extra_script
    text = text.replace("</body>", scripts + "</body>")
    if 'class="page-enter"' not in text:
        text = re.sub(r"<body[^>]*>", '<body class="page-enter">', text, count=1)
    path.write_text(text, encoding="utf-8")
    print("externalized", path.name)


def overview_block(meta):
    return f"""
<section class="service-overview" aria-labelledby="overview-heading">
  <div class="overview-card reveal">
    <h2 id="overview-heading">Service Overview</h2>
    <p>{meta["overview"]}</p>
  </div>
</section>
"""


def before_after_block(meta):
    return f"""
<section class="before-after-section" aria-labelledby="ba-heading">
  <div class="section">
    <h2 class="section-title" id="ba-heading">See the Difference</h2>
    <p class="section-sub">Real transformations from our Chennai customers</p>
  </div>
  <div class="before-after-grid">
    <div class="ba-panel">
      <div class="ba-label before">Before</div>
      <div class="ba-visual before-bg" role="img" aria-label="Before cleaning">😷</div>
      <p class="ba-caption">{meta["before"]}</p>
    </div>
    <div class="ba-panel">
      <div class="ba-label after">After</div>
      <div class="ba-visual after-bg" role="img" aria-label="After cleaning">✨</div>
      <p class="ba-caption">{meta["after"]}</p>
    </div>
  </div>
</section>
"""


def upgrade_service_page(filename: str, meta: dict):
    path = ROOT / filename
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"<title>.*?</title>", f"<title>{meta['title']}</title>", text, count=1)
    if 'meta name="description"' not in text:
        text = text.replace(
            "<meta charset",
            f'<meta name="description" content="{meta["desc"]}">\n<meta charset',
            1,
        )
    else:
        text = re.sub(
            r'<meta name="description" content="[^"]*">',
            f'<meta name="description" content="{meta["desc"]}">',
            text,
            count=1,
        )
    text = text.replace(
        '<button class="nav-search"',
        '<a href="contact.html" class="nav-book-btn">Book Now</a>\n  <button class="nav-search" style="display:none"',
        1,
    )
    if "service-overview" not in text:
        insert = overview_block(meta) + BENEFITS + before_after_block(meta)
        text = text.replace('<div class="page-layout">', insert + '\n<div class="page-layout">', 1)
    if "booking-cta" not in text:
        text = text.replace(
            "<!-- FOOTER -->\n<footer>",
            BOOKING_CTA + "\n<!-- FOOTER -->\n<footer>",
            1,
        )
    if 'class="page-enter"' not in text:
        text = re.sub(r"<body[^>]*>", '<body class="page-enter">', text, count=1)
    if 'js/service-detail.js' not in text:
        text = text.replace("</body>", '<script src="js/service-detail.js" defer></script>\n</body>')
    path.write_text(text, encoding="utf-8")
    print("upgraded", filename)


def fix_index_cards():
    path = ROOT / "index.html"
    text = path.read_text(encoding="utf-8")
    replacements = [
        ('href="services.html" class="service-card">\n        <div class="service-img">\n          <img src="images/floor2.png"',
         'href="bedroom-cleaning.html" class="service-card">\n        <div class="service-img">\n          <img src="images/Bedroom.png"'),
    ]
    for old, new in replacements:
        if old in text:
            text = text.replace(old, new)
    text = re.sub(
        r'<div class="footer-links">\s*<a href="#">Home Deep Cleaning</a>.*?</div>\s*</div>\s*<div>\s*<div class="footer-col-title">Company</div>',
        '''<div class="footer-links">
          <a href="bedroom-cleaning.html">Bedroom Cleaning</a>
          <a href="livingroom-cleaning.html">Living Room</a>
          <a href="kitchen-cleaning.html">Kitchen Cleaning</a>
          <a href="bathroom-cleaning.html">Bathroom Cleaning</a>
          <a href="services.html">All Services</a>
        </div>
      </div>
      <div>
        <div class="footer-col-title">Company</div>''',
        text,
        flags=re.S,
    )
    path.write_text(text, encoding="utf-8")


def main():
    externalize_main_page(ROOT / "index.html")
    externalize_main_page(
        ROOT / "services.html",
        '<script src="js/services.js" defer></script>\n',
    )
    externalize_main_page(ROOT / "contact.html")
    body = ROOT / "contact.html"
    t = body.read_text(encoding="utf-8")
    if "page-card" not in t:
        t = t.replace('class="contact-section"', 'class="contact-section page-card"', 1)
    body.write_text(t, encoding="utf-8")
    fix_index_cards()
    for fname, meta in SERVICE_PAGES.items():
        upgrade_service_page(fname, meta)
    print("Upgrade complete.")


if __name__ == "__main__":
    main()
