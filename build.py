"""Generates the static pages in public/. Run: python3 build.py
Edit text here, then re-run and commit. (Gallery uploads do NOT need this — use the dashboard.)"""
from pathlib import Path

SITE_URL = "https://tourismyp-outdoor-club-g9hj.netlify.app"
OUT = Path(__file__).parent / "public"

NAV = [("index.html", "Home"), ("games.html", "Cultural Games"), ("biking.html", "Trail Mechanics"),
       ("knots.html", "Bushcraft Knots"), ("kitchen.html", "Wild Kitchen"), ("gallery.html", "Gallery")]


def img(name, alt, cls="", lightbox=True, loading="lazy"):
    lb = f' data-lightbox data-caption="{alt}"' if lightbox else ""
    c = f' class="{cls}"' if cls else ""
    return f'<img src="/img/{name}.jpg" alt="{alt}"{c} loading="{loading}" decoding="async"{lb}>'


def page(file, title, desc, body, og_img="hero-classroom"):
    links = "".join(
        f'<a href="/{"" if f == "index.html" else f}"{" aria-current=\"page\"" if f == file else ""}'
        f'{" class=\"nav-cta\"" if f == "gallery.html" else ""}>{label}</a>' for f, label in NAV)
    path = "" if file == "index.html" else file
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE_URL}/{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE_URL}/img/{og_img}.jpg">
<meta property="og:url" content="{SITE_URL}/{path}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#06505a">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%230b8f9c'/><path d='M18 74 42 34l14 22 8-12 18 30z' fill='%23f3c24b'/></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Work+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/"><span class="brand-mark">▲</span><span>TourismYP<small>Outdoor Club · BTT 413</small></span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav">{links}</nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <h4>TourismYP Outdoor Club</h4>
        <p>Promoting self-reliance, wilderness skills, and outdoor recreation.</p>
        <p><a href="mailto:tourismypclub@gmail.com">tourismypclub@gmail.com</a></p>
        <p>Organized &amp; documented by the 2026 Expedition Cohort.</p>
      </div>
      <div>
        <h4>Field Projects</h4>
        <ul><li><a href="/games.html">Cultural Games</a></li><li><a href="/biking.html">Trail Mechanics</a></li><li><a href="/knots.html">Bushcraft Knots</a></li><li><a href="/kitchen.html">Wild Kitchen</a></li></ul>
      </div>
      <div>
        <h4>Explore</h4>
        <ul><li><a href="/gallery.html">Photo Gallery</a></li><li><a href="/#about">About the Cohort</a></li><li><a href="/#services">What We Offer</a></li></ul>
      </div>
    </div>
    <div class="legal"><span>© 2026 TourismYP Outdoor Club. All rights reserved.</span><span>Documented strictly for educational and outdoor recreation training.</span></div>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
{'<script src="/assets/gallery.js" defer></script>' if file == "gallery.html" else ''}
{'<script src="/assets/home.js" defer></script>' if file == "index.html" else ''}
</body>
</html>
"""
    (OUT / file).write_text(html)


def next_link(prev, nxt):
    p = f'<a class="btn btn-dark" href="/{prev[0]}">← {prev[1]}</a>' if prev else "<span></span>"
    n = f'<a class="btn btn-gold" href="/{nxt[0]}">{nxt[1]} →</a>'
    return f'<section style="padding:40px 0 70px"><div class="wrap next-page">{p}{n}</div></section>'


# ---------------- HOME ----------------
home = f"""
<section class="hero" style="padding:0">
  <div class="slides" aria-hidden="true">
    {img("hero-classroom", "The BTT 413 cohort in session", "bg slide active", False, "eager")}
    {img("njorori-1", "Njorori on the field", "bg slide", False)}
    {img("bike-track", "Track sprints on red clay", "bg slide", False)}
    {img("knots-demo-4", "Knot demonstration", "bg slide", False)}
    {img("kati-1", "Kati, the evasion game", "bg slide", False)}
    {img("bamboo", "In and Out the Bamboo Forest", "bg slide", False)}
  </div>
  <div class="dots" role="group" aria-label="Choose slide"></div>
  <div class="wrap">
    <span class="tag">TourismYP · BTT 413</span>
    <h1>Adventure Awaits</h1>
    <p class="lede">Practical campcraft, trail mechanics, and field dispatches by BTT Tourism Young Professionals.</p>
    <div class="btns"><a class="btn btn-gold" href="#portfolio">See our field projects</a><a class="btn btn-ghost" href="/gallery.html">Open the gallery</a></div>
  </div>
</section>

<section id="about">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow">Who we are</span>
      <h2>The next generation of outdoor recreation and tourism practitioners</h2>
      <p>Driven by adventure, teamwork, and environmental stewardship, our cohort documents essential field skills — from trail mechanics and campcraft to outdoor safety and cultural play.</p>
      <p>Together, we aim to design meaningful outdoor experiences that inspire, educate, and lead.</p>
    </div>
    <div class="photo reveal">{img("cohort-field", "The cohort gathered on the field")}</div>
  </div>
</section>

<section class="on-grad">
  <div class="wrap split rev">
    <div class="reveal">
      <span class="eyebrow">Introduction</span>
      <h2>Four squads. One field day. Every moment on camera.</h2>
      <p>We divided into specialized teams to test real-world outdoor skills on the field, while our media crew captured every moment, repair, and race on camera.</p>
      <p>Each squad took charge of a core craft — reviving Kenyan heritage games, diagnosing and racing trail bikes, mastering heavy-duty camp knots, and preparing fresh meat safely over open coals.</p>
    </div>
    <div class="photo reveal">{img("games-opening", "Opening the field day")}</div>
  </div>
</section>

<section id="portfolio">
  <div class="wrap">
    <span class="eyebrow">Portfolio</span>
    <h2>Our field projects</h2>
    <p class="muted" style="max-width:60ch">Each project below has its own page with the full story, techniques and photos.</p>
    <div class="cards" style="margin-top:32px">
      <a class="card reveal" href="/games.html">{img("njorori-1", "Traditional games on the field", lightbox=False)}<div class="card-body"><span class="pill">Cultural Games</span><h3>Traditional Games</h3><p>Preserving local heritage through traditional cultural games and educating participants on their significance.</p><div class="more">Read more →</div></div></a>
      <a class="card reveal" href="/biking.html">{img("bike-track", "Trail bike sprints on the red clay track", lightbox=False)}<div class="card-body"><span class="pill">Biking</span><h3>Trail Mechanics</h3><p>Field fixes every trail rider needs: pulling wheels, hunting leaks, patching flats and testing at speed.</p><div class="more">Read more →</div></div></a>
      <a class="card reveal" href="/knots.html">{img("knots-demo-4", "Knot demonstration indoors", lightbox=False)}<div class="card-body"><span class="pill">Campcraft</span><h3>Knot Masters</h3><p>Interactive knot-tying skills and education that built confidence and teamwork.</p><div class="more">Read more →</div></div></a>
      <a class="card reveal" href="/kitchen.html">{img("kitchen-prep", "Preparing food at the field station", lightbox=False)}<div class="card-body"><span class="pill">Food Prep &amp; Safety</span><h3>Expedition Food Safety</h3><p>A complete food safety approach for outdoor expeditions, from station setup to the shared feast.</p><div class="more">Read more →</div></div></a>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="split">
      <div class="reveal">
        <span class="eyebrow">Traditional Games</span><h2>Reviving heritage through play</h2>
        <p><strong>Background.</strong> This project focused on preserving local heritage through traditional cultural games and educating participants on their significance.</p>
        <p><strong>Solution.</strong> We organized community workshops to promote these games, resulting in increased engagement and appreciation for local traditions.</p>
      </div>
      <div class="grid-photos reveal" style="grid-template-columns:1fr 1fr;margin:0">{img("games-tug", "Team game on the field")}{img("games-team", "Players working together in a game")}</div>
    </div>
    <div class="split rev" style="margin-top:70px">
      <div class="reveal">
        <span class="eyebrow">Campcraft</span><h2>Knot Masters</h2>
        <p><strong>Background.</strong> The client sought to engage participants through interactive knot-tying skills and education during outdoor activities.</p>
        <p><strong>Solution.</strong> We developed an engaging curriculum that enhanced knot-tying skills and fostered teamwork among participants.</p>
      </div>
      <div class="grid-photos reveal" style="grid-template-columns:1fr 1fr;margin:0">{img("knots-group1", "Knot-tying session")}{img("knots-demo-3", "Group practising knots")}</div>
    </div>
    <div class="split" style="margin-top:70px">
      <div class="reveal">
        <span class="eyebrow">Food Preparation &amp; Safety</span><h2>Expedition Food Safety</h2>
        <p><strong>Background.</strong> The client needed a comprehensive food safety plan for outdoor expeditions to ensure participant safety.</p>
        <p><strong>Solution.</strong> Implemented guidelines and training led to improved safety standards and participant confidence during food preparation.</p>
      </div>
      <div class="photo reveal">{img("kitchen-prep", "Food prep station in the field")}</div>
    </div>
  </div>
</section>

<section id="latest" hidden>
  <div class="wrap">
    <span class="eyebrow">Fresh from the field</span>
    <h2>Latest photos</h2>
    <div class="grid-photos" id="latestGrid"></div>
    <div class="btns"><a class="btn btn-dark" href="/gallery.html">See the full gallery →</a></div>
  </div>
</section>

<section class="on-grad" id="videos">
  <div class="wrap">
    <span class="eyebrow">Watch</span>
    <h2>Videos</h2>
    <div class="vgrid" id="videoGrid"><p class="vempty">Videos from the field will appear here soon.</p></div>
  </div>
</section>

<section id="services">
  <div class="wrap split">
    <div class="photo tall reveal">{img("services-session", "Cohort member during a planning session")}</div>
    <div class="reveal">
      <span class="eyebrow">Services</span>
      <h2>Explore diverse offerings for outdoor education</h2>
      <p class="muted">Hands-on sessions our cohort can design and lead for schools, clubs and outdoor groups.</p>
      <div class="services"><span>Cultural Games</span><span>Trail Mechanics</span><span>Campcraft Skills</span><span>Expedition Food Safety</span><span>Culinary Adventures</span></div>
      <div class="btns"><a class="btn btn-dark" href="mailto:tourismypclub@gmail.com">Contact the club</a><a class="btn btn-gold" href="/gallery.html">View the gallery</a></div>
    </div>
  </div>
</section>
"""
page("index.html", "TourismYP Outdoor Club · BTT 413 | Adventure Awaits",
     "Practical campcraft, trail mechanics, Kenyan heritage games and expedition food safety, documented by BTT 413 Tourism Young Professionals.", home)

# ---------------- GAMES ----------------
games_list = [
    ("Kati", "Swahili for “in the middle”", "Multi-directional agility, evasion, and team revival.", ["kati-1", "kati-2", "kati-3"]),
    ("Brikicho", "Kenyan version of hide and seek", "Spatial stealth, tactical cover, and sprint speed.", ["brikicho"]),
    ("Njorori", "A footwork and rhythm game", "Rhythm, balance, and coordinated footwork.", ["njorori-1", "njorori-2"]),
    ("Nyama Nyama", "Designed to train a sharp mind under pressure", "Cognitive reaction time, active listening, and mental focus.", ["nyama-1", "nyama-2"]),
    ("In and Out the Bamboo Forest", "A fun singing circle game", "Weaving under raised arms, building teamwork, rhythm, and trust.", ["bamboo"]),
]
feats = ""
for i, (name, sub, skill, pics) in enumerate(games_list, 1):
    ps = "".join(img(p, f"{name} game on the field") for p in pics)
    feats += f"""<article class="feature reveal"><div><div class="num">GAME {i:02d}</div><h3>{name}</h3><p class="sub">{sub}</p><span class="skill">{skill}</span></div><div class="pics">{ps}</div></article>"""
games = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Cultural Games</span>
  <h1>Heritage in Motion: Kenyan Street Play Revival</h1>
  <p class="lede">Stepping onto the field, the cohort transformed it into a living showcase of Kenyan playground heritage.</p>
</div></section>
<section><div class="wrap split">
  <div class="reveal"><span class="eyebrow">The showcase</span><h2>Five dynamic rounds</h2>
  <p>Participants moved from the high-stakes tactical evasion of <strong>Kati</strong> and the suspenseful stealth of <strong>Brikicho</strong> (Hide and Seek) to the rhythmic footwork of <strong>Njorori</strong>, the rapid cognitive reflexes of <strong>Nyama Nyama</strong>, and the cooperative circle flow of <strong>In and Out the Bamboo Forest</strong>.</p></div>
  <div class="photo reveal">{img("games-opening", "The cultural games team introducing the session")}</div>
</div></section>
<section class="alt"><div class="wrap">
  <span class="eyebrow">Featured games</span><h2>The games in this reel</h2>
  <div class="feature-list">{feats}</div>
</div></section>
<section class="on-grad"><div class="wrap"><p class="quote quote-wide">“This live demonstration proved that indigenous recreation fosters agility, split-second decision-making, and deep community bonding using nothing more than open space, rhythmic song, shared energy and laughter.”</p></div></section>
{next_link(("index.html", "Home"), ("biking.html", "Trail Mechanics"))}
"""
page("games.html", "Heritage in Motion: Kenyan Street Games | TourismYP",
     "Kati, Brikicho, Njorori, Nyama Nyama and In and Out the Bamboo Forest: the BTT 413 cohort revives traditional Kenyan playground games.", games, "njorori-1")

# ---------------- BIKING ----------------
bike_feats = [
    ("Wheel Clinic &amp; Field Stand", "Hands-on wheel cleaning and diagnostics", "Inverting frames directly on the turf to pull wheels, inspect spoke tension, and scrub down rims — ensuring clean, true-spinning wheels before hitting rough trails.", ["bike-clinic", "bike-field"]),
    ("Leak Patrol &amp; Rim Scrub", "Wheel care", "Hunting down sneaky tire leaks with water diagnostics while scrubbing field grit off rims and spokes to ensure clean rolling and sharp brake response.", ["bike-leak-1", "bike-leak-2", "bike-leak-3"]),
    ("Track Sprints &amp; Speed Test", "The final race", "Taking freshly tuned rides straight onto the red clay track for head-to-head sprints, testing tire grip, chain tension, and high-speed handling under full pedal power. This officially wrapped up our activities for the day.", ["bike-track"]),
]
bf = ""
for i, (t, s, d, pics) in enumerate(bike_feats, 1):
    ps = "".join(img(p, t.replace("&amp;", "&")) for p in pics)
    bf += f"""<article class="feature reveal"><div><div class="num">STAGE {i:02d}</div><h3>{t}</h3><p class="sub">{s}</p><p>{d}</p></div><div class="pics">{ps}</div></article>"""
biking = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Biking</span>
  <h1>Trail-Ready: Off-Grid Bicycle Mechanics</h1>
  <p class="lede">Nothing beats the thrill of hitting backcountry trails on two wheels — until a flat tire leaves you stranded miles away from help.</p>
</div></section>
<section><div class="wrap split">
  <div class="reveal"><span class="eyebrow">Why it matters</span><h2>Know your machine inside out</h2>
  <p>Real adventure biking isn't just about riding fast; it's about knowing your machine inside out and staying completely self-reliant when you are off the grid.</p>
  <p>Get hands-on with the essential field fixes every trail rider needs before heading into the wild. We break down the complete trailside rescue: pulling wheels without damaging gears, hunting down sneaky inner-tube leaks on the spot, and sealing flats with bulletproof patches.</p></div>
  <div class="grid-photos reveal" style="grid-template-columns:1fr 1fr;margin:0">{img("bike-flat", "A bike laid down on the field before repairs")}{img("bike-field", "Riders gathering bikes for the clinic")}</div>
</div></section>
<section class="alt"><div class="wrap"><span class="eyebrow">The field day</span><h2>From diagnosis to the final race</h2><div class="feature-list">{bf}</div></div></section>
{next_link(("games.html", "Cultural Games"), ("knots.html", "Bushcraft Knots"))}
"""
page("biking.html", "Trail-Ready: Off-Grid Bicycle Mechanics | TourismYP",
     "Wheel clinics, leak patrol and track sprints: the BTT 413 cohort's guide to self-reliant trail bike repairs.", biking, "bike-track")

# ---------------- KNOTS ----------------
knots_names = ["Overhand Knot", "Figure 8 Loop", "Slip Knot", "Clove Hitch", "Bowline", "Square Knot", "Cow Hitch", "Mooring Hitch", "Prusik Knot", "Timber Hitch", "Carrick Bend", "Taut-Line Hitch"]
knots = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Campcraft</span>
  <h1>Expedition Rigging: Essential Bushcraft Knots</h1>
  <p class="lede">A reliable knot is the backbone of any wilderness campsite.</p>
</div></section>
<section><div class="wrap split">
  <div class="reveal"><span class="eyebrow">Live demonstration</span><h2>Cordage craft under real tension</h2>
  <p>In this interactive demonstration, the group explored essential cordage craft, showing how to anchor temporary shelters, suspend gear safely, and bundle expedition packs.</p>
  <p>From the unbreakable loop of the <strong>Bowline</strong> to the weather-adjusting grip of the <strong>Taut-Line hitch</strong>, the club tested practical knots under real outdoor tension.</p>
  <div class="services">{''.join(f'<span>{k}</span>' for k in knots_names)}</div></div>
  <div class="photo reveal">{img("knots-demo-4", "Knot demonstration in front of the class")}</div>
</div></section>
<section class="alt"><div class="wrap">
  <span class="eyebrow">Reference</span><h2>How each knot is made</h2>
  <p class="muted">Tap the chart to zoom in.</p>
  <div class="photo reveal" style="margin-top:20px">{img("knot-chart", "Chart: how each knot is made, step by step").replace('loading="lazy"', 'loading="lazy" style="aspect-ratio:auto;object-fit:contain;background:#efe3cf"')}</div>
</div></section>
<section><div class="wrap"><span class="eyebrow">In action</span><h2>The demonstration</h2>
  <div class="grid-photos">{img("knots-demo-1", "Presenter showing a knot")}{img("knots-demo-2", "Cohort member tying a knot")}{img("knots-demo-3", "Group practising together")}{img("knots-demo-5", "Knot practice up close")}{img("knots-group1", "Knot-tying session with the class")}{img("knots-group2", "Presenter during the knots session")}</div>
</div></section>
{next_link(("biking.html", "Trail Mechanics"), ("kitchen.html", "Wild Kitchen"))}
"""
page("knots.html", "Expedition Rigging: Essential Bushcraft Knots | TourismYP",
     "Bowline, taut-line hitch, clove hitch and more: the BTT 413 cohort's live demonstration of essential bushcraft knots.", knots, "knot-chart")

# ---------------- KITCHEN ----------------
kitchen = f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Food Preparation &amp; Safety</span>
  <h1>The Wild Kitchen: Off-Grid Food Prep &amp; Campfire Safety</h1>
  <p class="lede">How the cohort kept every stage clean and safe — from station setup to the shared expedition feast.</p>
</div></section>
<section><div class="wrap">
  <div class="split">
    <div class="photo reveal">{img("kitchen-prep", "The field kitchen prep station")}</div>
    <div class="reveal"><span class="eyebrow">Our approach</span><h2>Safety first, from raw to roasted</h2><p>Every step was designed around clear zones, clean tools and enough heat to make the food safe to share.</p></div>
  </div>
  <div class="steps">
    <article class="step reveal"><h3>Field Sanitization &amp; Station Setup</h3><dl>
      <div><dt>Dedicated prep zones</dt><dd>Clear physical boundaries separating raw protein zones from clean dining areas.</dd></div>
      <div><dt>Improvised wash stations</dt><dd>For frequent hand rinsing and cleaning gear between handling raw fish and goat cuts.</dd></div></dl></article>
    <article class="step reveal"><h3>Fresh Fish: Rapid Prep &amp; Acid Stabilization</h3><dl>
      <div><dt>Immediate field dressing</dt><dd>Rapid scaling, gutting, and cleaning with sanitized water to eliminate internal bacteria before heat could trigger spoilage.</dd></div>
      <div><dt>Citrus stabilization</dt><dd>Leveraging natural lemon and lime marinades to drop surface pH, slowing bacterial growth while tenderizing delicate fillets.</dd></div></dl></article>
    <article class="step reveal"><h3>Fresh Goat: Field Dressing, Live-Fire Roasting &amp; The Feast</h3><dl>
      <div><dt>Ethical field slaughter</dt><dd>Controlled, humane handling and rapid dispatch using sanitized blades, keeping the work area strictly elevated from dirt and ground runoff.</dd></div>
      <div><dt>Precision skinning &amp; dressing</dt><dd>Suspending the carcass off the ground to peel the hide cleanly, carefully eviscerating internal organs without puncturing the digestive tract to prevent microbial contamination.</dd></div>
      <div><dt>Primal butchery &amp; cut separation</dt><dd>Breaking down the carcass into clean portions — ribs, shoulders, hindquarters, and soup cuts — on a dedicated butcher station using single-stroke cuts.</dd></div>
      <div><dt>Live-coals grilling (campfire choma)</dt><dd>Slow-roasting prime cuts over banked hardwood embers, basting with rock salt water to seal juices while ensuring deep heat penetration to kill foodborne pathogens.</dd></div>
      <div><dt>The expedition feast</dt><dd>Plating and sharing the hot cuts communally among the cohort, celebrating field self-reliance and the authentic Kenyan bush-dining tradition under the open sky.</dd></div></dl></article>
  </div>
</div></section>
<section class="alt"><div class="wrap">
  <span class="eyebrow">Documentation</span><h2>The Goat Slaughter</h2>
  <div class="warning" role="note"><span style="font-size:1.6rem">⚠️</span><div><strong>Viewer discretion is advised.</strong>The media below contains uncensored documentation of traditional livestock harvesting, field dressing, and butchery. All demonstrations were conducted following humane handling standards, strict field hygiene, and educational protocols.</div></div>
  <div class="grid-photos" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
    <div class="sensitive">{img("goat-1", "Field dressing demonstration")}<button type="button">Show photo</button></div>
    <div class="sensitive">{img("goat-2", "Butchery demonstration")}<button type="button">Show photo</button></div>
  </div>
</div></section>
{next_link(("knots.html", "Bushcraft Knots"), ("gallery.html", "Photo Gallery"))}
"""
page("kitchen.html", "The Wild Kitchen: Off-Grid Food Prep & Campfire Safety | TourismYP",
     "Field sanitization, fish prep, goat field dressing and campfire choma: expedition food safety by the BTT 413 cohort.", kitchen, "kitchen-prep")

# ---------------- GALLERY ----------------
gallery = """
<section class="page-hero"><div class="wrap">
  <span class="eyebrow">Gallery</span>
  <h1>Field Day Gallery</h1>
  <p class="lede">Every game, repair, knot and meal — captured by our media crew. New photos and videos appear here as soon as they are added.</p>
</div></section>
<section><div class="wrap">
  <div class="filters" role="toolbar" aria-label="Filter gallery"></div>
  <div class="masonry" id="gallery" aria-live="polite"></div>
</div></section>
"""
page("gallery.html", "Photo Gallery | TourismYP Outdoor Club",
     "Photos and videos from the BTT 413 field day: Kenyan heritage games, trail bike mechanics, bushcraft knots and the wild kitchen.", gallery, "njorori-2")

# sitemap + robots
urls = ["", "games.html", "biking.html", "knots.html", "kitchen.html", "gallery.html"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE_URL}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /api/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
print("built")

# ---- gallery manifest for the built-in photos (uploads come from the dashboard) ----
import json
G = [("Cultural Games","kati-1","Kati: agility and team revival"),("Cultural Games","kati-2","Kati on the field"),("Cultural Games","kati-3","Kati: evasion round"),
("Cultural Games","brikicho","Brikicho: Kenyan hide and seek"),("Cultural Games","njorori-1","Njorori: rhythm and footwork"),("Cultural Games","njorori-2","Njorori: coordinated steps"),
("Cultural Games","nyama-1","Nyama Nyama: reaction and focus"),("Cultural Games","nyama-2","Nyama Nyama: the circle"),("Cultural Games","bamboo","In and Out the Bamboo Forest"),
("Cultural Games","games-tug","Team game on the field"),("Cultural Games","games-team","Players working together"),("Cultural Games","games-opening","Opening the field day"),
("Trail Mechanics","bike-flat","The flat tire challenge"),("Trail Mechanics","bike-field","Bikes laid out for the clinic"),("Trail Mechanics","bike-clinic","Wheel clinic and field stand"),
("Trail Mechanics","bike-leak-1","Leak patrol"),("Trail Mechanics","bike-leak-2","Rim scrub"),("Trail Mechanics","bike-leak-3","Wheel care"),("Trail Mechanics","bike-track","Track sprints on red clay"),
("Knots","knot-chart","How each knot is made"),("Knots","knots-demo-1","Knot demonstration"),("Knots","knots-demo-2","Knot practice"),("Knots","knots-demo-3","Group knot session"),
("Knots","knots-demo-4","Live knot demonstration"),("Knots","knots-demo-5","Knot practice up close"),("Knots","knots-group1","Knot-tying session"),("Knots","knots-group2","Presenter in the knots session"),
("Wild Kitchen","kitchen-prep","Field kitchen prep station"),("Cohort","hero-classroom","The cohort in session"),("Cohort","cohort-field","The cohort on the field"),("Cohort","services-session","Planning session")]
(OUT/"gallery.json").write_text(json.dumps([{"id":n,"src":f"/img/{n}.jpg","category":c,"caption":t,"builtin":True} for c,n,t in G]))
