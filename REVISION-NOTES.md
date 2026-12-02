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

## 29 November 2026 — client configurator changes
- Removed the standalone Push Opening style option; the style selector now offers Bay Window instead.
- For Casement PVC windows taller than 980 mm, the illustration adds a top push-opening/transom section above the main casement sash.
- Corrected the casement opening indicators and handle positions so the left and right opening sashes show handles on their outer edges, matching the client's reference screenshot.
- Added a Bay Window illustration with a fixed centre section and two opening side casements. Selecting Bay Window sets a default height of 1500 mm and a three-section layout.
- Bay-window height threshold and geometry should still be confirmed by the client against his promised technical reference before treating this as a manufacturing drawing. The configurator remains a visual quote aid; final dimensions/design require survey confirmation.

## Client-requested configurator update (29 Nov 2026)

Implemented in source and rebuilt `dist/`:
- Added Sash Window as a window opening style, with a two-sash vertical-sliding illustration and sliding direction markers.
- Kept Bay Window and its 1500 mm starting height / fixed-centre, opening-side layout.
- Removed Cream from the configurator swatches and quote-form colour list, and removed cream mentions from the relevant service copy.
- Added Black (RAL 9005) globally; labels now display White (RAL 9016) and Anthracite Grey (RAL 7016). Golden Oak and Rosewood are identified as woodgrain finishes, not RAL colours (RAL does not define these foil finishes).
- Restricted the Bi-fold configurator to Aluminium by forcing Aluminium and hiding the uPVC material choice.
- Added two three-panel bi-fold configurations: 2 folding sashes + 1 independent master sash (master door left/right selectable), and 3 folding sashes + 0 independent sash (folding direction left/right selectable). The illustration shows fold-direction arrows and handles.
- Included selected colour/RAL details and bi-fold configuration in the design summary and WhatsApp quote text.

Validation performed: Python build completed (32 indexable pages); `node --check` passed for `site.js` and `configurator.js`; Python compilation passed for `build.py` and `content.py`.

Notes requiring client sign-off: confirm the exact Sash Window hardware/arrow convention, the Bi-fold folding stack direction/hinge detail against the manufacturer's technical drawings, and the exact white/black finish codes with the chosen profile supplier. Woodgrain foil finishes have no universal RAL number.


## 2 December 2026 — latest client request
- Added the supplied Sash Window reference image (external/internal views) beneath the Sash Window option in the configurator. The configurator already includes the vertical sliding sash illustration and style selection logic.
- Updated the Google Reviews links to the newly supplied Google Maps profile URL in both site configuration and CMS data.
- Added a permanent Vercel redirect for the supplied legacy path `/double-glazing-ilford` to `/areas/east-london/`. The redirect destination must be confirmed by the client; additional legacy URLs require the old sitemap or URL list.
- Added `vercel.json` with the Python static-site build command, `dist` output directory and redirect configuration.
- Added `SEO-INDEXING-CHECKLIST.md` with the generated sitemap URL, priority pages for URL inspection and remaining Search Console steps.
- Added `HANDOVER-STATUS.md` to distinguish repository/source handover from provider account transfers, identify the static-site/CMS limitations, and list client access required for Google Search Console and account ownership changes.
