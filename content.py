"""Page content: services, areas, gallery, FAQs and blog posts."""

SERVICES = [
  {
    "slug": "new-windows-doors", "group": "New installations", "name": "New Windows & Doors", "short": "New windows & doors", "tag": "Installation and replacement across London",
    "icon": "window", "img": "card-new-windows-doors", "alt": "Anthracite grey French doors with side panel fitted by Sam Double Glazing Ltd",
    "title": "New Windows & Doors London | Installation & Replacement | Sam Double Glazing Ltd",
    "desc": "New uPVC and aluminium windows and doors installed and replaced across London — French, patio, bi-fold and sliding doors. Free quotes: 07399 331633.",
    "intro": "We install and replace uPVC and aluminium windows and doors across London — measured, supplied and fitted by our own team, with the old frames taken away.",
    "offer": ["<a href=\"{R}services/upvc-windows/\">uPVC windows</a> — casement and tilt &amp; turn", "<a href=\"{R}services/aluminium-windows/\">Aluminium windows</a> — slim, modern frames",
              "<a href=\"{R}services/french-doors/\">French doors</a>", "<a href=\"{R}services/patio-doors/\">Patio doors</a>", "<a href=\"{R}services/bifold-doors/\">Bi-fold doors</a>",
              "<a href=\"{R}services/aluminium-sliding-doors/\">Aluminium sliding doors</a>", "Front and back doors", "<a href=\"{R}services/conservatories/\">Conservatories</a> and <a href=\"{R}services/roof-lanterns/\">roof lanterns</a>"],
    "benefits": ["Warmer, quieter rooms", "Better security with multi-point locking", "Colours: white, cream, anthracite grey, golden oak and rosewood", "10-Year Frame Guarantee: Frames – 10 years, Glass – 5 years, Locking mechanisms – 2 years"],
    "faqs": [
      ("Do I need measurements to get a quote?", "No. Send a photo and a rough idea of the size if you have it — we measure everything properly at the free survey."),
      ("Can I design my window or door online first?", "Yes — try our <a href=\"{R}design-your-window/\">3D designer</a> to choose the style, colour, glass and handles, then send the design with your quote request."),
    ],
  },
  {
    "slug": "upvc-windows", "group": "Windows", "name": "uPVC Windows", "short": "uPVC windows", "tag": "Warm, low-maintenance and made to measure",
    "icon": "window", "img": "card-upvc-windows", "alt": "White uPVC windows and back door fitted by Sam Double Glazing Ltd",
    "title": "uPVC Windows London | Supply & Installation | Sam Double Glazing Ltd",
    "desc": "Made-to-measure uPVC windows supplied and fitted across London. Warmer, quieter, more secure homes. Free quotes — call or WhatsApp 07399 331633.",
    "intro": "Made-to-measure uPVC double glazed windows, supplied and fitted by our own team across London — warmer, quieter and more secure rooms with no painting ever again.",
    "offer": ["Casement and tilt & turn windows", "Replacement of single glazing or old double glazing", "White, cream, anthracite grey and woodgrain (golden oak, rosewood) finishes", "Clear or obscure (frosted) glass", "Multi-point locking and child-safe restrictors", "Removal of your old windows and tidy making-good"],
    "benefits": ["Rooms stay warmer and lose less heat", "Less outside noise from traffic and neighbours", "Better security with multi-point locking", "No painting — just wipe the frames clean"],
    "energy": True,
    "faqs": [
      ("How long do uPVC windows last?", "Good quality uPVC windows that are fitted properly last for many years with very little maintenance. Our 10-Year Frame Guarantee covers Frames – 10 years, Glass – 5 years and Locking mechanisms – 2 years."),
      ("Do you remove the old windows?", "Yes. We take out the old frames, fit the new windows, seal and finish them, and take the old windows away."),
    ],
  },
  {
    "slug": "aluminium-windows", "group": "Windows", "name": "Aluminium Windows", "short": "Aluminium windows", "tag": "Slim frames, more glass, a modern look",
    "icon": "window", "img": "card-aluminium-windows", "alt": "Slim dark grey aluminium window frame",
    "title": "Aluminium Windows London | Slim Modern Frames | Sam Double Glazing Ltd",
    "desc": "Aluminium windows supplied and fitted across London — slim, strong frames with more glass and a modern finish. Free quotes on 07399 331633.",
    "intro": "Aluminium windows have slimmer, stronger frames than uPVC, so you get more glass, more light and a clean modern look — ideal for extensions, modern homes and flats.",
    "offer": ["Casement and tilt & turn aluminium windows", "Slim sightlines for maximum daylight", "Powder-coated colours, including black and anthracite grey", "Dual colour — one colour outside, another inside", "Double glazed sealed units", "Removal of old windows and tidy finishing"],
    "benefits": ["Strong frames that stay straight and true", "More glass and more light than bulkier frames", "Colour finishes that won't need painting", "A sharp, modern look inside and out"],
    "faqs": [
      ("Aluminium or uPVC — which should I choose?", "uPVC is warm and great value, and it's the most popular choice for homes. Aluminium costs more but gives slimmer frames and a more modern look. We'll talk you through both when we quote."),
      ("Can the inside be a different colour from the outside?", "Yes — dual-colour frames are available, for example anthracite grey outside and white inside."),
    ],
  },
  {
    "slug": "french-doors", "group": "Doors", "name": "French Doors", "short": "French doors", "tag": "A classic pair of doors to the garden",
    "icon": "door", "img": "card-french-doors", "alt": "White uPVC French door with side panel fitted by Sam Double Glazing Ltd",
    "title": "French Doors London | uPVC & Aluminium | Sam Double Glazing Ltd",
    "desc": "uPVC and aluminium French doors supplied and fitted across London, with optional side panels. Free, no-obligation quotes — 07399 331633.",
    "intro": "French doors are a pair of doors that open from the middle — a classic, affordable way to open a kitchen or living room up to the garden.",
    "offer": ["uPVC and aluminium French doors", "Outward or inward opening", "Side panels and top lights for extra light", "Georgian bar options for a traditional look", "Multi-point locking and secure hinges", "Fitting into existing or new openings"],
    "benefits": ["More light and easy garden access", "Suits both period and modern homes", "Often the most affordable garden door", "Warm double glazed panels"],
    "faqs": [
      ("Can French doors fit a small opening?", "Yes — French doors suit smaller openings well. Adding side panels makes the opening feel wider and lets in more light."),
      ("Bifold, sliding or French doors?", "It depends on the size of the opening and how you use the room. Our <a href=\"{R}blog/bifold-vs-sliding-vs-french-doors/\">comparison guide</a> explains the differences."),
    ],
  },
  {
    "slug": "patio-doors", "group": "Doors", "name": "Patio Doors", "short": "Patio doors", "tag": "Big glass panels that slide open",
    "icon": "bifold", "img": "illus-patio-doors", "alt": "Illustration of a white sliding patio door partly open",
    "title": "Patio Doors London | uPVC Sliding Patio Doors | Sam Double Glazing Ltd",
    "desc": "uPVC patio doors supplied and fitted across London — large glass panels, smooth sliding and secure locking. Free quotes on 07399 331633.",
    "intro": "Patio doors give you big panels of glass and a clear view of the garden, sliding open without needing any space for doors to swing.",
    "offer": ["uPVC sliding patio doors", "Two, three and four panel layouts", "Smooth-running sliding tracks", "Secure multi-point locking", "White, grey and woodgrain finishes", "Replacement of old, stiff patio doors"],
    "benefits": ["Lots of daylight and a clear view", "No swing space needed", "Warm double glazed panels", "Good value for wide openings"],
    "faqs": [
      ("My old patio door is hard to slide — can you help?", "Often the rollers or track can be repaired. If the door is worn out, we'll quote for a replacement. See <a href=\"{R}services/window-door-repairs/\">window and door repairs</a>."),
      ("What's the difference between patio and aluminium sliding doors?", "Both slide. Aluminium sliding doors have slimmer frames and can take larger panels; uPVC patio doors are a warmer, more affordable option."),
    ],
  },
  {
    "slug": "bifold-doors", "group": "Doors", "name": "Bi-fold Doors", "short": "Bi-fold doors", "tag": "Open the whole wall to the garden",
    "icon": "bifold", "img": "illus-bifold-doors", "alt": "Charcoal aluminium bi-fold doors folded open onto a garden patio",
    "title": "Bi-fold Doors London | Aluminium & uPVC Bifolds | Sam Double Glazing Ltd",
    "desc": "Aluminium and uPVC bi-fold doors supplied and fitted across London. Fold the whole wall open to the garden. Free quotes — 07399 331633.",
    "intro": "Bi-fold doors fold back like a concertina so you can open almost the whole width of the room to the garden — perfect for kitchens, extensions and summer.",
    "offer": ["Aluminium and uPVC bi-fold doors", "2 to 6 panel layouts", "Fold inward or outward, to the left or right", "A 'traffic door' for everyday use", "Low threshold options", "Colours including black, anthracite grey and white"],
    "benefits": ["Opens the full width of the opening", "Brings the garden into the room", "Secure locking on every panel", "Warm double glazed panels"],
    "faqs": [
      ("What is a traffic door?", "A single panel that opens on its own, like a normal door, so you don't have to fold the whole set back for everyday use."),
      ("How many panels do I need?", "It depends on the width of the opening — we keep each panel a sensible width so the doors look right and run smoothly, and we'll recommend a layout with your quote."),
    ],
  },
  {
    "slug": "aluminium-sliding-doors", "group": "Doors", "name": "Aluminium Sliding Doors", "short": "Aluminium sliding doors", "tag": "Slim frames and huge glass panels",
    "icon": "bifold", "img": "illus-sliding-doors", "alt": "Dark framed aluminium sliding patio doors opening onto a garden",
    "title": "Aluminium Sliding Doors London | Sam Double Glazing Ltd",
    "desc": "Slim aluminium sliding doors supplied and fitted across London — huge glass panels, smooth running and secure locking. Free quotes: 07399 331633.",
    "intro": "Aluminium sliding doors have very slim frames and large glass panels, giving you the best possible view of the garden when they're closed.",
    "offer": ["Two, three and four panel aluminium sliders", "Slim frames for maximum glass", "Smooth, easy-running rollers", "Multi-point locking", "Powder-coated colours, single or dual colour", "Fitting into extensions and existing openings"],
    "benefits": ["The most glass and the best view", "No swing space needed", "Strong, long-lasting frames", "Modern, minimal look"],
    "faqs": [
      ("Sliding doors or bi-fold doors?", "Sliding doors give bigger panes of glass and a better view when closed; bi-folds open more of the width. Our <a href=\"{R}blog/bifold-vs-sliding-vs-french-doors/\">guide</a> compares them."),
      ("Are aluminium sliding doors secure?", "Yes — they come with multi-point locking, and we can fit toughened or laminated safety glass."),
    ],
  },
  {
    "slug": "conservatories", "group": "Conservatories & roofs", "name": "Conservatories", "short": "Conservatories", "tag": "Extra living space full of light",
    "icon": "home", "img": "illus-conservatory", "alt": "Illustration of a white conservatory",
    "title": "Conservatories London | uPVC Conservatories | Sam Double Glazing Ltd",
    "desc": "uPVC conservatories designed, supplied and fitted across London, plus repairs and glass replacement for existing conservatories. Free quotes: 07399 331633.",
    "intro": "A conservatory adds a bright extra room to your home — a dining space, playroom, office or somewhere to enjoy the garden all year.",
    "offer": ["New uPVC conservatories in a range of styles", "Double glazed windows and doors throughout", "Replacement of failed or misted conservatory glass", "Repairs to conservatory doors, locks and hinges", "Help with layout and design"],
    "benefits": ["More living space without moving house", "Natural light all year round", "Direct access to the garden", "Low-maintenance uPVC frames"],
    "faqs": [
      ("Do I need planning permission for a conservatory?", "Many conservatories fall under permitted development, but it depends on the size, position and your property. We'll explain what applies when we survey, and you can check with your local council."),
      ("Can you replace glass in my existing conservatory?", "Yes — we replace misted, cracked or broken conservatory glass units. See <a href=\"{R}services/double-glazed-glass-replacement/\">glass replacement</a>."),
    ],
  },
  {
    "slug": "roof-lanterns", "group": "Conservatories & roofs", "name": "Roof Lanterns", "short": "Roof lanterns", "tag": "Daylight for flat roofs and extensions",
    "icon": "skylight", "img": "card-roof-lanterns", "alt": "White roof lantern fitted on a flat roof",
    "title": "Roof Lanterns London | Flat Roof Skylights | Sam Double Glazing Ltd",
    "desc": "Roof lanterns supplied and fitted across London for flat-roof extensions, kitchens and orangeries. Free, no-obligation quotes — 07399 331633.",
    "intro": "A roof lantern is a glazed roof light that sits on a flat roof, flooding the room below with daylight — ideal for kitchen extensions and orangeries.",
    "offer": ["Aluminium roof lanterns for flat roofs", "Sizes to suit your extension", "Double glazed, energy-efficient glass", "Self-cleaning and solar-control glass options", "Replacement of old or leaking roof lights"],
    "benefits": ["Far more daylight than wall windows", "Makes deep extensions feel open and bright", "Slim, modern frames", "Warm double glazing"],
    "faqs": [
      ("Will a roof lantern make the room too hot?", "Solar-control glass helps keep the room comfortable in summer. We'll recommend the right glass for which way your roof faces."),
      ("Can you replace an existing roof light?", "Yes — we can replace old, leaking or misted roof lights with a modern roof lantern."),
    ],
  },
  {
    "slug": "misted-glass-replacement", "group": "Glass & repairs", "name": "Misted Glass Replacement", "short": "Misted glass replacement", "tag": "Clear glass again — no new window needed",
    "icon": "glass", "img": "card-misted-glass", "alt": "Misted window before and the same window clear after the glass was replaced",
    "title": "Misted Glass Replacement London | Failed Double Glazing Units | Sam Double Glazing Ltd",
    "desc": "Misted or foggy double glazing replaced across London. New sealed units fitted into your existing frames — no new window needed. Free quotes: 07399 331633.",
    "intro": "Condensation between the panes means the seal on the glass unit has failed. We replace just the sealed unit in your existing frame, so your window is clear again without the cost of a new window.",
    "offer": ["New sealed glass units made to measure", "Fitted into your existing uPVC or aluminium frames", "Clear, obscure and toughened glass", "Windows, doors and conservatories", "New glazing packers and seals where needed"],
    "benefits": ["Much cheaper than a new window", "Clear glass and a warmer room again", "Usually done in a single visit once the unit is made", "Glass – 5 years guarantee"],
    "faqs": [
      ("Why is my double glazing misty between the panes?", "The seal around the unit has failed and moist air has got in. Wiping won't help — the unit needs replacing. Our <a href=\"{R}blog/misted-double-glazing-how-to-fix-it/\">misted glass guide</a> explains more."),
      ("Do I need a whole new window?", "Usually not. If the frame is sound, we just replace the sealed glass unit."),
    ],
  },
  {
    "slug": "double-glazed-glass-replacement", "group": "Glass & repairs", "name": "Double Glazed Glass Replacement", "short": "Glass replacement", "tag": "Broken, cracked or old glass units replaced",
    "icon": "glass", "img": "card-broken-glass", "alt": "Cracked window glass before and replaced glass after",
    "title": "Double Glazed Glass Replacement London | Broken Glass | Sam Double Glazing Ltd",
    "desc": "Broken, cracked or old double glazed glass units replaced across London — windows, doors and conservatories. Open 7 days 9am–5pm. Call 07399 331633.",
    "intro": "Broken, cracked or old double glazed units replaced with new energy-efficient glass — in windows, doors and conservatories across London.",
    "offer": ["Broken and cracked glass units replaced", "Toughened and laminated safety glass", "Obscure (frosted) glass for privacy", "Upgrades to more energy-efficient glass", "Windows, doors and conservatory roofs"],
    "benefits": ["Safe and secure again quickly", "Warmer rooms with modern glass", "No need to replace the frame", "Open 7 days, 9am – 5pm"],
    "faqs": [
      ("My glass is broken — how quickly can you help?", "Call us on <a href=\"tel:{TEL}\">{PHONE}</a> — we're open 7 days, 9am to 5pm. We'll make the window or door safe and secure and arrange the new glass unit."),
      ("Do doors need safety glass?", "Glass in and around doors, and low-level glass, usually needs to be toughened or laminated safety glass. We'll always fit the right type."),
    ],
  },
  {
    "slug": "window-door-repairs", "group": "Glass & repairs", "name": "Window & Door Repairs", "short": "Window & door repairs", "tag": "Hinges, locks, handles and dropped doors",
    "icon": "wrench", "img": "card-window-hinge", "alt": "Rusted window hinge before and new hinge after",
    "title": "Window & Door Repairs London | uPVC Repairs | Sam Double Glazing Ltd",
    "desc": "uPVC and aluminium window and door repairs across London: hinges, locks, handles, dropped doors and draughty frames. Free quotes — 07399 331633.",
    "intro": "Most window and door problems don't need a new window or door. We repair what's there and only replace the parts that are broken.",
    "offer": ["<strong>Hinges</strong> — stiff, sagging or broken hinges replaced", "<strong>Locks and handles</strong> — faulty multi-point locks and snapped handles", "<strong>Dropped uPVC doors</strong> — adjusted and re-packed so they close and lock", "<strong>Patio and sliding doors</strong> — rollers and tracks repaired", "<strong>Draughty frames</strong> — seals and gaskets replaced"],
    "benefits": ["Usually far cheaper than replacing", "Security restored", "Draughts and leaks stopped", "Send a photo for a quick price"],
    "faqs": [
      ("My uPVC door has dropped and won't lock — do I need a new one?", "Usually not. A dropped door can normally be adjusted and re-packed so it closes and locks properly again."),
      ("Can you repair windows you didn't fit?", "Yes — we repair most uPVC and aluminium windows and doors, whoever fitted them."),
    ],
  },
]

REGIONS = [
  {"slug": "north-london", "name": "North London",
   "places": ["Islington", "Camden", "Haringey", "Barnet", "Enfield", "Highgate", "Finchley", "Tottenham", "Wood Green", "Hampstead"],
   "postcodes": ["N1","N2","N3","N4","N5","N6","N7","N8","N9","N10","N11","N12","N13","N14","N15","N16","N17","N18","N19","N20","N21","N22","NW1","NW2","NW3","NW4","NW5","NW6","NW7","NW8","NW9","NW10","NW11","EN1","EN2","EN3","EN4"],
   "intro": "From Victorian terraces in Islington and Haringey to family homes in Barnet and Enfield, we fit and repair windows and doors right across North London."},
  {"slug": "east-london", "name": "East London",
   "places": ["Ilford", "Barking", "Dagenham", "Romford", "Stratford", "Walthamstow", "Leyton", "East Ham", "Hackney", "Bow", "Woodford", "Chadwell Heath"],
   "postcodes": ["E1","E2","E3","E4","E5","E6","E7","E8","E9","E10","E11","E12","E13","E14","E15","E16","E17","E18","E20","IG1","IG2","IG3","IG4","IG5","IG6","IG7","IG8","IG11","RM1","RM2","RM3","RM5","RM6","RM7","RM8","RM9","RM10","RM11","RM12","RM13","RM14"],
   "intro": "Our base is in Ilford, so East London is home. We cover every E, IG and RM postcode — from Stratford and Hackney to Barking, Dagenham and Romford."},
  {"slug": "south-london", "name": "South London",
   "places": ["Croydon", "Lewisham", "Greenwich", "Bromley", "Brixton", "Peckham", "Clapham", "Streatham", "Wimbledon", "Sutton", "Bexleyheath", "Woolwich"],
   "postcodes": ["SE1","SE2","SE3","SE4","SE5","SE6","SE7","SE8","SE9","SE10","SE11","SE12","SE13","SE14","SE15","SE16","SE17","SE18","SE19","SE20","SE21","SE22","SE23","SE24","SE25","SE26","SE27","SE28","SW2","SW4","SW8","SW9","SW11","SW12","SW15","SW16","SW17","SW18","SW19","SW20","CR0","CR4","CR7","BR1","BR2","BR3","SM1","SM4","DA6","DA7"],
   "intro": "We fit and repair windows and doors across South London — Croydon, Lewisham, Greenwich, Bromley, Wandsworth, Lambeth, Southwark and beyond."},
  {"slug": "west-london", "name": "West London",
   "places": ["Ealing", "Hammersmith", "Fulham", "Chiswick", "Acton", "Shepherd's Bush", "Hounslow", "Harrow", "Wembley", "Richmond", "Kingston", "Uxbridge"],
   "postcodes": ["W2","W3","W4","W5","W6","W7","W8","W9","W10","W11","W12","W13","W14","SW3","SW5","SW6","SW7","SW10","SW13","SW14","TW1","TW2","TW3","TW4","TW5","TW7","TW8","TW9","UB1","UB2","UB3","UB5","UB6","UB8","HA0","HA1","HA2","HA3","HA9","KT1","KT2","KT3"],
   "intro": "From Ealing and Hammersmith to Harrow, Hounslow and Richmond, we supply, fit and repair windows and doors across West London."},
  {"slug": "central-london", "name": "Central London",
   "places": ["City of London", "Westminster", "Soho", "Mayfair", "Marylebone", "Holborn", "Clerkenwell", "Pimlico", "Victoria", "Covent Garden"],
   "postcodes": ["EC1","EC2","EC3","EC4","WC1","WC2","W1","SW1"],
   "intro": "Flats, mansion blocks and period homes in Central London — replacement windows and doors, misted glass replacement and repairs."},
]

GALLERY = [
  ("work-rosewood-french-doors", "Rosewood uPVC French doors", "Doors", "doors", "Rosewood-effect uPVC French doors fitted in a brick wall"),
  ("work-white-french-door", "White uPVC French door with side panel", "Doors", "doors", "White uPVC door with a fixed glazed side panel"),
  ("work-rosewood-window", "Rosewood uPVC window", "Windows", "windows", "Rosewood-effect uPVC casement window with top opener"),
  ("work-white-windows-back-door", "White uPVC windows and back door", "Windows", "windows", "White uPVC windows and a half-glazed back door"),
  ("work-back-door-windows", "New back door and windows", "Doors", "doors", "New white uPVC back door and windows fitted on a rear wall"),
  ("work-roof-lantern", "Roof lantern", "Roofs", "roof", "White roof lantern fitted on a flat roof"),
]
HOME_WORK = [g[0] for g in GALLERY]

HOME_FAQS = [
  ("How much do new windows or doors cost?", "Every job is different — the price depends on the size, style, material and number of windows or doors. Send us a few photos with rough sizes using the <a href=\"{R}contact/\">quote form</a> or on WhatsApp and we'll give you a free, no-obligation quote. We don't publish prices because every job is measured and made to order."),
  ("How long does fitting take?", "We'll confirm the fitting time with your quote. As a general guide, a single window takes a few hours and a typical house is often done in one to two days. Repairs, such as replacing a misted glass unit, are usually finished in one visit."),
  ("What guarantee do you give?", "Our 10-Year Frame Guarantee: Frames – 10 years, Glass – 5 years, Locking mechanisms – 2 years. We're also fully insured."),
  ("Which areas do you cover?", "All of London — North, East, South, West and Central London, including every E, IG and RM postcode. See <a href=\"{R}areas/\">areas we cover</a>."),
  ("My glass is broken — can you help quickly?", "Yes — we're open 7 days a week, 9am to 5pm. Call <a href=\"tel:{TEL}\">{PHONE}</a> and we'll make it safe and arrange the new glass."),
]

POSTS = [
  {
    "slug": "misted-double-glazing-how-to-fix-it", "cat": "Repairs",
    "title": "Misted double glazing: why it happens and how to fix it",
    "h1": "Misted double glazing: why it happens and how to fix it without a new window",
    "desc": "Condensation between your window panes means the sealed unit has failed. Here's why it happens, why wiping won't help, and how it's fixed without replacing the whole window.",
    "img": "card-misted-glass", "alt": "Misted window before and clear after the glass was replaced", "mins": 4,
    "body": """
<p>If your windows look cloudy or have droplets of water <em>between</em> the two panes of glass, you're not alone — it's one of the most common window problems we see across London. The good news is that it usually doesn't mean you need a new window.</p>

<h2>Inside, outside or in between?</h2>
<p>First, check where the condensation is:</p>
<ul>
<li><strong>On the inside of the glass (room side):</strong> this is normal condensation from cooking, showers, drying clothes and breathing. Better ventilation — opening trickle vents, using extractor fans — usually sorts it out.</li>
<li><strong>On the outside of the glass:</strong> on cool mornings this can actually be a good sign. It means your glazing is keeping the heat inside, so the outer pane stays cold.</li>
<li><strong>Between the panes:</strong> this means the sealed unit has failed. This is the one that needs fixing.</li>
</ul>

<h2>Why the seal fails</h2>
<p>A double glazed window is built around a <strong>sealed glass unit</strong>: two panes of glass with a spacer bar around the edge and a sealed gap between them. The spacer contains a drying agent that keeps the gap free of moisture.</p>
<p>Over the years, sunshine, temperature changes and movement in the frame can weaken the seal. Once it fails, damp air gets in, the drying agent becomes saturated, and moisture condenses on the inside faces of the glass — exactly where you can't wipe it.</p>
<p>Common causes include age, a unit that was badly fitted or not packed properly, blocked drainage in the frame, and damage to the edge of the glass.</p>

<h2>Why it's worth fixing</h2>
<ul>
<li>A failed unit doesn't insulate as well, so the room loses more heat.</li>
<li>Misting gets worse over time, and can leave permanent white staining on the glass.</li>
<li>It makes the window look tired, which matters if you're selling or letting.</li>
</ul>

<h2>The fix: a new sealed unit, not a new window</h2>
<p>In most cases we don't need to touch the frame. We measure the glass, have a new sealed unit made to size, then remove the old unit and fit the new one into your existing frame, with new glazing packers and seals where needed.</p>
<p>It's usually much cheaper than replacing the whole window, and it's normally done in a single visit once the new unit is ready.</p>
<p>If the frame itself is damaged, rotten or badly draughty, we'll tell you honestly and quote for a replacement window instead.</p>

<h2>What about "de-misting" services?</h2>
<p>Some companies drill holes in the glass to dry out the gap. It can improve the look for a while, but it doesn't restore the seal, so we recommend a new sealed unit for a lasting fix.</p>

<h2>Get a price</h2>
<p>Send us a photo of the misted window with a rough size, and we'll give you a free quote. Glass is guaranteed for 5 years.</p>
"""
  },
  {
    "slug": "bifold-vs-sliding-vs-french-doors", "cat": "Doors",
    "title": "Bifold vs sliding vs French doors: which suits your home?",
    "h1": "Bifold vs sliding vs French doors: which suits your London home?",
    "desc": "Bifold, sliding or French doors? A plain-English comparison of light, space, security and cost to help you choose the right garden doors.",
    "img": "card-french-doors", "alt": "White uPVC French door with side panel", "mins": 5,
    "body": """
<p>If you're opening up a kitchen, living room or extension to the garden, the big question is which type of door to choose. Here's a straightforward comparison of the three most popular options.</p>

<h2>Bifold doors</h2>
<p>Bifolds are made of several narrow panels that fold back against each other like a concertina, so you can open almost the whole width of the opening.</p>
<ul>
<li><strong>Best for:</strong> wide openings and people who want an indoor–outdoor feel in summer.</li>
<li><strong>Good to know:</strong> there are more frames across the glass, so the view is a little more broken up when the doors are closed. The folded panels also need space at the side.</li>
<li><strong>Handy extra:</strong> most bifolds can have a "traffic door" — a single panel that opens on its own for everyday use.</li>
</ul>

<h2>Sliding patio doors</h2>
<p>Sliding doors have large glass panels that glide past each other on tracks.</p>
<ul>
<li><strong>Best for:</strong> maximum light and the best view when closed, and rooms where there's no space for doors to swing.</li>
<li><strong>Good to know:</strong> you can only open part of the width at once — usually half on a two-panel door.</li>
<li><strong>Handy extra:</strong> modern aluminium sliders have slim frames and smooth running.</li>
</ul>

<h2>French doors</h2>
<p>French doors are a pair of doors that open from the middle, usually outwards.</p>
<ul>
<li><strong>Best for:</strong> smaller openings, period homes and anyone who wants a classic look.</li>
<li><strong>Good to know:</strong> the doors need clear space to swing open. Adding side panels makes a small opening feel bigger and lets in more light.</li>
<li><strong>Handy extra:</strong> often the most affordable of the three.</li>
</ul>

<h2>Quick comparison</h2>
<ul>
<li><strong>Most light when closed:</strong> sliding doors</li>
<li><strong>Widest opening:</strong> bifold doors</li>
<li><strong>Smallest openings:</strong> French doors</li>
<li><strong>No swing space needed:</strong> sliding doors</li>
</ul>

<h2>uPVC or aluminium?</h2>
<p>uPVC is warm, low maintenance and good value. Aluminium is stronger, so the frames can be slimmer and the glass bigger — which is why it's popular for bifolds and large sliders. Both come in a range of colours.</p>

<h2>Security</h2>
<p>All three types can be fitted with multi-point locking and toughened or laminated safety glass. We'll explain the locking on any door we quote for.</p>

<h2>Still not sure?</h2>
<p>Send us a photo of the opening and rough measurements, tell us how you use the room, and we'll recommend the best option with a free quote.</p>
"""
  },
  {
    "slug": "adding-a-roof-window-to-your-loft", "cat": "Skylights",
    "title": "Adding a roof window to your loft: what to know",
    "h1": "Adding a roof window to your loft: what to know before you start",
    "desc": "Thinking of adding a roof window or skylight to your loft? Planning rules, Building Regulations, sizing and positioning explained in plain English.",
    "img": "card-roof-lanterns", "alt": "White roof lantern fitted on a flat roof", "mins": 5,
    "body": """
<p>A roof window can turn a dark loft into a bright, usable room. Because it sits in the slope of the roof, it lets in far more daylight than a wall window of the same size. Here's what to think about before you go ahead.</p>

<h2>Do you need planning permission?</h2>
<p>In many cases, no. Roof windows on houses are often allowed under "permitted development", as long as they don't stick out too far from the roof slope and side-facing ones use obscure glass and are high enough or non-opening.</p>
<p>The rules are different for <strong>flats and maisonettes</strong>, <strong>listed buildings</strong> and homes in <strong>conservation areas</strong>, and some London streets have extra restrictions. If any of these apply, check with your local council before you order.</p>

<h2>What about Building Regulations?</h2>
<p>Cutting a new opening in the roof changes the structure, so the roof timbers around the window need to be supported properly. New windows also need to meet the energy-efficiency rules. If the loft is being converted into a bedroom, there are fire-escape requirements too — some roof windows are designed to double as an escape window.</p>
<p>We'll explain what applies to your roof when we quote.</p>

<h2>Choosing the size and position</h2>
<ul>
<li><strong>Height:</strong> place the window so you can see out comfortably when standing, and reach the handle easily.</li>
<li><strong>Width:</strong> sizes are usually chosen to fit between the roof rafters, which avoids extra structural work.</li>
<li><strong>Two smaller or one large?</strong> Two windows side by side often spread light more evenly than one big one.</li>
<li><strong>Which side of the roof:</strong> south-facing windows give the most sunlight but can get warm in summer — blinds help.</li>
</ul>

<h2>Opening styles</h2>
<ul>
<li><strong>Centre-pivot:</strong> the most common type, easy to clean from inside.</li>
<li><strong>Top-hung:</strong> opens outward from the top, giving a clearer view out.</li>
<li><strong>Fixed:</strong> for light only, in places you can't reach.</li>
</ul>

<h2>Replacing an old roof window</h2>
<p>If an existing roof window leaks, has misted glass or is hard to open, it can often be replaced with a modern one of the same size, which keeps the work simple.</p>

<h2>Get a quote</h2>
<p>Send us a photo of the roof and the room, plus a rough idea of size, and we'll give you a free quote.</p>
"""
  },
]
