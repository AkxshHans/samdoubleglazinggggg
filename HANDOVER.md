> **Hosting note:** This older guide contains Netlify-specific setup steps. The current live deployment has been using Vercel. Use `HANDOVER-STATUS.md` as the authoritative current transfer checklist; do not follow the Netlify OAuth instructions unless the site is deliberately moved to Netlify.

# Sam Double Glazing: website handover

## What's in this project
| File / folder | What it is |
|---|---|
| `site_config.py` | Business details, email, tracking IDs, old-URL redirects, GitHub repo name |
| `content.py` | Text for the services, areas, FAQs and blog posts |
| `data/` | Reviews, recent-work photos and review-site links. **Edited from the admin panel** |
| `src/` | Images, styles, scripts, favicon. Photos uploaded in the admin panel go in `src/images/uploads` |
| `build.py` | Builds the finished website into `dist/` |
| `netlify.toml`, `requirements.txt` | Tell Netlify how to build the site |

Every page is pre-rendered HTML, so Google sees the full text in the page source.

## 1. Put the project on GitHub
1. Create a GitHub repository, e.g. `sam-double-glazing` (it can be private).
2. Upload **everything in this project folder except `dist/` and `__pycache__/`**.
3. In `site_config.py`, set `GITHUB_REPO = "your-username/sam-double-glazing"`.

## 2. Connect it to Netlify (free)
1. netlify.com → **Add new site → Import an existing project → GitHub**, then pick the repository.
2. Netlify reads `netlify.toml` itself: build command `python3 build.py`, publish directory `dist`. Click **Deploy**.
3. You get a test link like `https://sam-double-glazing.netlify.app`. Send this to Sam to check.
4. Every change to the repo, including edits made in the admin panel, rebuilds the site automatically in about a minute.

## 3. Enquiries: FormSubmit (current configuration)
- The current quote form posts to **FormSubmit** at `info@samdoubleglazingltd.co.uk` (`FORM_BACKEND = "formsubmit"` in `site_config.py`).
- On the first submission, FormSubmit sends an activation email to the recipient mailbox. The mailbox owner must open that email and activate the form before normal enquiry delivery can be relied on. If the button does not open, open the message in a browser, or long-press the button and copy/open its link.
- This current setup does **not** save submissions in Netlify → Forms. Do not promise Sam a Netlify submissions inbox unless the form is deliberately migrated to Netlify Forms and retested.
- After activation, submit a second test enquiry and confirm it arrives at `info@samdoubleglazingltd.co.uk`. Also test a photo attachment. Do not mark the form as production-ready until both are verified.
- The form includes a hidden honeypot field and UTM/referrer fields. FormSubmit handles the email delivery and its own spam controls.
- Each enquiry includes where the customer came from: `utm_source`, `utm_medium` and `utm_campaign` (e.g. facebook / paid_social / winter_bifolds), the Google or Facebook ad click ID, the referring site and the landing page. Visits without UTM tags are labelled automatically, e.g. google / organic, instagram / social, (direct).
- To tag adverts, add UTM parameters to the links, e.g. `https://samdoubleglazingltd.co.uk/?utm_source=facebook&utm_medium=paid_social&utm_campaign=winter_bifolds`.
- Netlify's free plan includes a monthly limit on form submissions. Check the current limit in Netlify's pricing if Sam expects many enquiries.

## 4. Admin panel: reviews, photos, review links
Address: `https://samdoubleglazingltd.co.uk/admin/` (or the Netlify test link + `/admin/`).

One-time setup:
1. Create a GitHub **OAuth App** (GitHub → Settings → Developer settings → OAuth Apps → New): Homepage URL = the site address, Authorization callback URL = `https://api.netlify.com/auth/done`.
2. Netlify → **Site configuration → Access & security → OAuth → Install provider → GitHub**. Paste the Client ID and Client Secret.
3. Sam signs in at `/admin/` with the GitHub account that owns or can edit the repository.

In the admin panel Sam can:
- **Reviews**: add real reviews from Google, MyBuilder or MyJobQuote (name, area, platform, stars, exact text). Never invent reviews.
- **Recent work photos**: upload job photos with a title, category and area. Photos are resized and compressed to WebP under 200 KB automatically. The first 6 appear on the homepage.
- **Review sites**: profile links, score, star count, review count, and any official badge code (MyJobQuote has one: in your MyJobQuote account, open the badges page and click "Copy Badge Code").

## 5. Tracking and cookie banner
Fill these in `site_config.py`, push to GitHub, and the site rebuilds:
- `GA_ID`: GA4 measurement ID (`G-…`), **or** `GTM_ID`: Google Tag Manager (`GTM-…`). Use one per GA4 property.
- `META_PIXEL_ID`: Meta Pixel ID.

Once any ID is set, a cookie banner appears with **Accept all / Reject / Manage**, and nothing loads until the visitor chooses. Google's Consent Mode defaults to "denied". There's also a "Cookie settings" link in the footer.

Events sent (GA4 and the data layer for Tag Manager):
| Event | When |
|---|---|
| `generate_lead` | Quote form sent (counted on the thank-you page) |
| `phone_click` | Any phone number tapped |
| `whatsapp_click` | Any WhatsApp button |
| `email_click` | Email address clicked |
| `configurator_start` | First choice made in the configurator |
| `design_complete` | "Get a quote for this design", "Send on WhatsApp" or "Download" clicked |
| `send_design_whatsapp` | "Send this design on WhatsApp" clicked |

Meta Pixel: `Lead` on enquiries, `Contact` on phone, WhatsApp and email clicks.
In GA4, mark `generate_lead`, `phone_click` and `whatsapp_click` as key events (conversions).

## 6. Domain samdoubleglazingltd.co.uk
1. Netlify → **Domain management → Add domain** → `samdoubleglazingltd.co.uk`.
2. At the domain registrar, either point the nameservers to Netlify or add the records Netlify shows (an A record for `@` and a CNAME for `www`). Netlify then issues HTTPS automatically.
3. Old site pages: list them in `REDIRECTS` in `site_config.py`, e.g. `"services.html": "services/"`. They become permanent 301 redirects.
4. Google Search Console: add a Domain property, verify with the DNS TXT record, and submit `https://samdoubleglazingltd.co.uk/sitemap.xml`.

## 7. Still needed from Sam
- Logo: replace `src/images/logo.svg` and the favicon files.
- Real job photos: upload them in the admin panel (Recent work), or replace the files in `src/images` with the same names.
- Review profile links and real reviews: add them in the admin panel.
- Social media links: `SOCIAL` in `site_config.py`.
- Confirm that info@samdoubleglazingltd.co.uk receives email.
- Read the Terms & Conditions, especially the deposit wording, and the FAQ answers on cost and fitting time.

## 8. Quoted separately
The full Three.js 3D configurator: real 3D model, sizes in mm, panel-layout suggestions, opening/fixed panels, inside/outside colours, open/close animation, zoom. The current configurator is a 2D drawing that turns.
