"""Site settings — edit this file, then run `python3 build.py`.

Anything left empty ("") is simply hidden on the site until it is filled in.
"""

DOMAIN = "https://samdoubleglazingltd.co.uk"
BRAND = "Sam Double Glazing Ltd"
LEGAL_NAME = "Sam Double Glazing Limited"   # official company name
SHORT_LEGAL = "Sam Double Glazing Ltd"     # correct short form
COMPANY_NO = "16634728"
PHONE_DISPLAY = "07399 331633"
PHONE_TEL = "+447399331633"
WHATSAPP = "447399331633"
EMAIL = "info@samdoubleglazingltd.co.uk"        # shown on the site
FORM_EMAIL = "info@samdoubleglazingltd.co.uk"   # where quote-form enquiries are delivered
ADDRESS = {"street": "Thornton Road", "town": "Ilford", "postcode": "IG1 2ER", "country": "GB"}
HOURS_TEXT = "Monday to Sunday, 9am – 5pm"
HOURS_SHORT = "Open 7 days, 9am – 5pm"

# Quote form: FormSubmit emails every enquiry (and photos as attachments) to FORM_EMAIL.
# The first test submission sends an activation email to FORM_EMAIL — click the link in it once.
FORM_ACTION = "https://formsubmit.co/" + FORM_EMAIL

# Google Analytics 4 measurement ID, e.g. "G-ABC123XYZ". Empty = no analytics, no cookie banner.
GA_ID = ""
# Google Search Console HTML-tag verification code (content="..." value). Empty = not added.
GSC_VERIFY = ""

# Social profiles — paste full URLs. Empty ones are hidden.
SOCIAL = {
    "facebook": "",
    "instagram": "",
    "tiktok": "",
}

# Review platforms.
#  url     : public profile link ("Read all reviews" button). A card only shows once it has a url or widget.
#  score   : headline score as text, e.g. "4.9" (Google / MyJobQuote) or "100%" (MyBuilder shows % positive)
#  stars   : number of stars to draw (e.g. 5), or None
#  count   : number of reviews / feedback, or None
#  widget  : official badge / widget HTML copied from the platform (e.g. MyJobQuote > Badges > Copy Badge Code)
REVIEW_PLATFORMS = [
    {"key": "google", "name": "Google", "color": "#4285F4", "letter": "G",
     "url": "https://maps.app.goo.gl/uBbdPT43oaHz8xc46?g_st=iwb",
     "score": "", "stars": None, "count": None, "unit": "reviews", "widget": ""},
    {"key": "mybuilder", "name": "MyBuilder", "color": "#e8542e", "letter": "M",
     "url": "", "score": "", "stars": None, "count": None, "unit": "feedback", "widget": ""},
    {"key": "myjobquote", "name": "MyJobQuote", "color": "#0a7cc1", "letter": "Q",
     "url": "", "score": "", "stars": None, "count": None, "unit": "reviews", "widget": ""},
]

# A few real customer reviews to show on the site (copy them from your profiles).
# Example: {"text": "Replaced our misted units quickly and left everything tidy.",
#           "name": "Sarah, Croydon", "platform": "Google", "stars": 5}
FEATURED_REVIEWS = []

# Old site URLs -> new pages, so Google rankings carry over.
# Example: "services.html": "services/", "contact-us.html": "contact/"
REDIRECTS = {
    "double-glazing-ilford": "areas/east-london/",
}

TAGLINE = "Windows • Doors • Double Glazing"

# ---------------------------------------------------------------- forms, tracking, admin
# "netlify": enquiries are saved in the Netlify dashboard (Forms) and emailed from there.
# "formsubmit": emails only (use when the site is NOT hosted on Netlify, e.g. a GitHub Pages test link).
FORM_BACKEND = "formsubmit"

# Tracking IDs — paste them in, then rebuild. Nothing loads until the visitor accepts cookies.
GTM_ID = ""          # Google Tag Manager, e.g. "GTM-ABC1234"
META_PIXEL_ID = ""   # Meta (Facebook/Instagram) Pixel, e.g. "123456789012345"
# GA_ID (above) = GA4 measurement ID, e.g. "G-ABC123XYZ". Use GA_ID or GTM_ID — not both for the same GA4 property.

# Admin panel (/admin): the GitHub repository that holds this project, "owner/repo-name".
GITHUB_REPO = "AkxshHans/samdoubleglazinggggg"

# Homepage cover video (silent, looping). Leave "" to show the still photo only.
# Put the approved clip in src/video/ and set e.g. HERO_VIDEO = "video/hero.mp4"
HERO_VIDEO = ""
