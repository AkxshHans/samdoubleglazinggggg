# Sam Double Glazing Ltd — revision package

This package is based on the supplied SDG-full-project.zip and keeps the existing Python static-site generator.

## Implemented in this revision
- Public-facing brand changed to **Sam Double Glazing Ltd** throughout generated page content and metadata; the registered legal name remains unchanged in structured legal/business details.
- Homepage hero redesigned for the requested cinematic layout, with a full-bleed image fallback, white lower-left heading, navy gradient and green WhatsApp quote CTA.
- Homepage service description, repair-photo WhatsApp CTA, Design Your Own link and form anchor moved below the hero.
- Homepage header quote CTA and homepage CTA-band link now jump to the existing quote form.
- Added the **Push Opening** window style to the configurator with a distinct top-hung opening indicator.
- Removed the sliding-door movement arrows and moved handles to the central meeting stiles.
- Homepage Google review section is ready to display verified Google rating/count and up to three supplied Google reviews in a swipeable carousel; no review content or rating was invented.

## Still required before final client approval
1. Supply the approved 15-second drone video. Until then, the existing real installation photo remains as the hero poster/fallback. Set `HERO_VIDEO = "video/hero.mp4"` in `site_config.py` after placing the approved MP4 at `src/video/hero.mp4`.
2. Supply the actual Google Business Profile/Maps URL, overall rating, review count and 2–3 original Google review texts with customer names. The supplied project's `data/reviews.json` is empty and `data/platforms.json` has no verified rating/count. Do not publish fabricated reviews.
3. Automatic Google review synchronisation is not configured. The current project supports CMS/manual review updates. An automatic feed requires a chosen provider/API and Sam's approval of any setup or recurring cost.
4. Confirm the provided work photos are the approved full set and replace any remaining illustrations/stock assets as required. The project already contains the supplied installation and before/after images.
5. Connect/verify the domain in Netlify and test email delivery to `info@samdoubleglazingltd.co.uk` before launch.

## Build and preview
From the project folder:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
python3 -m http.server 8000 --directory dist
```
Open http://localhost:8000. The included `dist/` folder is a preview build; regenerate it after editing source files.


## Temporary service-card imagery (28 Nov 2026)
- Replaced the Bi-fold Doors, Sliding Patio Doors and Conservatories illustration placeholders with AI-generated illustrative images for layout/testing.
- These are temporary illustrative visuals, **not verified photographs of Sam's installations**. Replace them with Sam's genuine project photos before presenting them as completed work or using them as portfolio evidence.
- Homepage video and Google reviews remain deferred. FormSubmit activation and a second successful delivery test remain pending with the client.
