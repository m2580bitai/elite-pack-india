#!/usr/bin/env python3
"""Builds the Elite Pack India site. Edit the content below, then run: python3 build.py"""
import hashlib
import json
from html import escape as e
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
URL = "https://m2580bitai.github.io/elite-pack-india/"
PHONE, PHONE_TEXT, WA = "+919599915429", "+91 95999 15429", "919599915429"
EMAIL = "elitepackindia@gmail.com"
ADDRESS = "B-10/A, Shish Ram Park, Uttam Nagar, New Delhi 110059"
HOURS = "Monday to Friday, 8 AM to 11 PM"
MAP = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3502.3503047944428!2d77.06383971482313!3d28.619261382423026!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x390d0502e6c2d1ab%3A0x15b7799345b05c43!2sElite%20Pack%20India%20(%20Band%20Sealer%2C%20Carton%20Strapping%20Taping%20Machine%2C%20Vacuum%20Packaging%20Machine%20%2C%20Induction%20sealing%20%2C%20Shrink%20Wrapping%20)!5e0!3m2!1sen!2sin!4v1653459266411!5m2!1sen!2sin'

JOBS = [("strap", "Strap"), ("tape", "Tape"), ("seal", "Seal pouches"), ("shrink", "Shrink wrap"), ("stretch", "Stretch wrap")]

# slug, job, name, card line, description, key points
M = [
("strapping", "strap", "Fully Automatic Strapping Machine", "PP strapping for general carton and box applications.",
 "An automatic machine for PP strapping, built for general applications and designed to give strong performance for its price.",
 ["Uses PP strapping", "Fully automatic operation", "Suited to general strapping applications", "Semi-automatic model also available"]),
("taping", "tape", "Carton Taping Machine", "Smooth carton sealing with a choice of belt drives.",
 "Seals cartons smoothly and helps protect your shipments. Choose the belt drive that suits your boxes, or ask us for an affordable customised version.",
 ["Side belt drive", "Side and top belt drive", "Bottom and top belt drive", "Customised options available"]),
("vacuum", "seal", "Double Chamber Vacuum Packing Machine", "Two chambers for faster, high-volume vacuum packing.",
 "A rugged machine for high-speed vacuum packing. The large chambers take bigger products, and the double chamber design shortens production time.",
 ["Two heavy-duty, oil-filled industrial rotary vacuum pumps", "Two wide-seal sealing bars per chamber", "Analog controls", "Casters for easy movement"]),
("band-sealer", "seal", "Band Sealer Machine", "Continuous sealing for individual pouches and bags.",
 "Seals individual pouches and bags automatically. Used for packing food, chemicals, engineering parts and industrial items.",
 ["Variable temperature control for different plastic grades", "Adjustable speed", "Vertical and horizontal sealing possible", "Several models available"]),
("auto-l-sealer", "shrink", "Automatic L-Sealer Machine", "Servo-driven sealing for large items such as frames.",
 "Designed to pack large goods such as photo frames and self-assembly furniture, with stable, consistent sealing.",
 ["Precise servo motor", "Works with different types of shrink film", "Touch panel for control and setup", "Quick changeover between settings"]),
("l-sealer-combo", "shrink", "L-Sealer Tunnel Combo", "Sealing and shrinking together in one unit.",
 "Semi-automatic and automatic L-sealers for manufacturers that need high packaging speed and the freedom to use different films.",
 ["Semi-automatic and automatic versions", "Suited to high packaging speeds", "Works with different types of film"]),
("auto-l-shrink", "shrink", "Fully Automatic L-Sealer with Shrink Tunnel", "Conveyor-fed, up to 25 packages per minute.",
 "Gentle product feed and a straight-line flow make this machine suitable for a wide variety of products, with quick product changes.",
 ["Processes up to 25 packages per minute", "Conveyor-fed automatic operation", "Accepts randomly spaced products", "Feed automatically or by hand"]),
("shrink", "shrink", "Shrink Wrapping Machine", "A flexible shrink tunnel for many kinds of packaging.",
 "A shrink tunnel machine that adapts to many packaging needs and works with several types of shrink film.",
 ["Suited to various packaging operations", "Works with several types of shrink film"]),
("sleeve", "shrink", "Automatic Sleeve Wrapper (Web Sealer)", "Bundle packing for bottles and multipacks.",
 "A web sealer for bottles and bundle packages. It can be modified or custom designed to suit your specification.",
 ["For bottles and bundle packages", "Can be modified to your specification", "Our sales team helps you define the requirement"]),
("stretch", "stretch", "Stretch Wrapping Machine", "Protects pallet loads from water, damp and dust.",
 "Wraps loads in stretch film to protect them from water, damp and dust. It is simple to use and reduces strain on workers.",
 ["Semi-automatic turntable stretch wrapper", "Automatic turntable stretch wrapper", "Fully automatic turntable stretch wrapper", "Customised to your needs and specifications"]),
("rotating-arm", "stretch", "Rotating Arm Stretch Wrapping Machine", "The arm moves around the load to secure it.",
 "A rotating arm wraps stretch film around the load, securing it to the pallet and protecting it during transport and storage.",
 ["Secures loads to pallets with stretch film", "Stabilises products for transport", "Protects products in storage"]),
("horizontal", "stretch", "Horizontal Stretch Wrapping Machine", "For long products such as profiles, doors and timber.",
 "Wraps long products and bundles that are difficult to handle on a vertical wrapping machine.",
 ["Aluminium profiles", "Doors and windows", "Timber", "Textiles and other long, narrow items"]),
("carton-wrap", "stretch", "Carton Box Wrapping Machine", "Secures and protects individual carton boxes.",
 "Secures carton boxes for shipping and storage, and protects them from dust and moisture.",
 ["Works with stretch film, shrink wrap and other specialised films", "Protects against dust and moisture", "Adds security during transport"]),
]
CLIENTS = ["Coca-Cola", "IKEA", "Nokia", "Amway", "Fujifilm", "Mother Dairy", "Borosil", "Continental", "Tata 1mg", "India Post", "Escorts Kubota", "Hindware", "Orient Electric", "DS Group", "Country Delight", "Blue Tokai", "DLF Hospitality", "Systemair", "IARI", "Tops", "Su-Kam", "Fire-Boltt", "GoMechanic", "Action", "Rajdhani Besan", "Yum Yum Cha"]
QUOTES = [
("Received vacuum sealing and packing machine at a very good price in comparison from the market. The concerned person was very cooperative and kind in terms of talking and providing service.", "Siya Kumar"),
("The approach is excellent, the demo is satisfactory, they have a variety of packaging machinery and materials.", "Amol Bhaskar"),
("We are very satisfied with the Elite Pack India. Especially, dealing with Mr. Satish is very transparent.", "Amit Seth"),
("Good and fast service, Experienced service team.", "Ravi Kumar"),
]

# slug: (best for, how it works, extra search words)
MORE = {
"strapping": ("Boxes and cartons", "Fully automatic", "pp strap strapping band binding box bundling"),
"taping": ("Cartons", "Belt driven", "tape taper tapping bopp carton sealer box sealer"),
"vacuum": ("Large products, high volumes", "Two chambers, analog controls", "vacuum food meat pouch chamber"),
"band-sealer": ("Individual pouches and bags", "Continuous", "band sealer pouch bag sealing heat plastic"),
"auto-l-sealer": ("Photo frames, self-assembly furniture", "Servo driven, touch panel", "l sealer frame furniture shrink film"),
"l-sealer-combo": ("High-speed manufacturing", "Semi-automatic or automatic", "l sealer tunnel combo shrink"),
"auto-l-shrink": ("A wide variety of products", "Conveyor fed, up to 25 packs per minute", "l sealer shrink tunnel conveyor high speed"),
"shrink": ("Various packaging operations", "Shrink tunnel", "shrink tunnel film heat"),
"sleeve": ("Bottles and bundle packages", "Automatic web sealer", "bottle bundle multipack water beverage web sealer"),
"stretch": ("Loads on pallets", "Semi to fully automatic turntable", "pallet wrapper stretch film turntable"),
"rotating-arm": ("Loads on pallets", "Rotating arm", "pallet wrapper stretch film arm"),
"horizontal": ("Long, narrow products", "Horizontal wrapping", "profile aluminium door window timber pipe textile long ring"),
"carton-wrap": ("Single carton boxes", "Wraps with film", "box wrapper carton film parcel"),
}
# What the visitor packs: key, label, [(machine, why it suits)]
PACK = [
("cartons", "Cartons and boxes", [("taping", "Closes the carton with tape, using a belt drive matched to your box."), ("strapping", "Binds the closed carton with PP strap."), ("carton-wrap", "Covers the carton in film to keep out dust and moisture.")]),
("pouches", "Pouches and bags", [("band-sealer", "Seals individual pouches continuously, with adjustable heat and speed."), ("vacuum", "Vacuum packs at volume, with two chambers to shorten production time.")]),
("bottles", "Bottles and multipacks", [("sleeve", "Wraps bottles into bundles, and can be customised to your pack."), ("shrink", "Shrinks the film tight around the pack.")]),
("retail", "Boxed retail products", [("auto-l-shrink", "Takes a wide variety of products at up to 25 packages per minute."), ("l-sealer-combo", "Seals and shrinks in one unit, in semi-automatic or automatic versions.")]),
("frames", "Frames and flat furniture", [("auto-l-sealer", "Designed for large goods such as photo frames and self-assembly furniture.")]),
("pallets", "Loaded pallets", [("stretch", "Wraps the load against water, damp and dust on a turntable."), ("rotating-arm", "Moves the film around the load to secure it to the pallet.")]),
("long", "Profiles, doors and timber", [("horizontal", "Handles long products that are awkward on a vertical wrapper.")]),
]
# name, text, machines, clients
INDUSTRIES = [
("Food and dairy", "Seal pouches, vacuum pack fresh products and close the cartons they ship in.", ["vacuum", "band-sealer", "taping"], ["Mother Dairy", "Country Delight", "DS Group", "Tops", "Rajdhani Besan"]),
("Beverages", "Bundle bottles into multipacks, then wrap full pallets for transport.", ["sleeve", "shrink", "stretch"], ["Coca-Cola", "Blue Tokai"]),
("Home and furniture", "Wrap frames, flat packs and long pieces so they arrive without dust or scratches.", ["auto-l-sealer", "horizontal", "carton-wrap"], ["IKEA", "Borosil", "Hindware"]),
("Electrical and electronics", "Shrink wrap retail boxes, then strap and tape the outer cartons.", ["auto-l-shrink", "strapping", "taping"], ["Nokia", "Orient Electric", "Systemair", "Su-Kam", "Fire-Boltt", "Fujifilm"]),
("Automotive and engineering", "Pack small parts in pouches, and secure heavier cartons and pallets.", ["band-sealer", "strapping", "stretch"], ["Continental", "Escorts Kubota", "GoMechanic"]),
("Retail and delivery", "Close, strap and wrap parcels quickly, in many different sizes.", ["taping", "strapping", "carton-wrap"], ["India Post", "Amway", "Tata 1mg"]),
]
LINE = [("shrink", "Shrink wrap", "Film tightens around the bottles in the heat tunnel.", "shrink"), ("tape", "Tape", "The carton folds shut and the taper closes the seam.", "taping"), ("strap", "Strap", "Two PP straps are pulled tight around the box.", "strapping"), ("stretch", "Stretch wrap", "The turntable spins while film climbs the pallet.", "stretch")]


def size(path):
    """Width and height of a .webp file, so pages do not jump while loading."""
    b = (ROOT / path).read_bytes()
    if b[12:16] == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF


def img(path, alt, up="", lazy=True):
    w, h = size(path)
    return f'<img src="{up}{path}" alt="{e(alt)}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}>'


BY = {m[0]: m for m in M}
ICON = {
"cartons": '<path d="M5 14 24 6l19 8v21l-19 8-19-8zM5 14l19 8 19-8M24 22v21M14 10l19 8v6"/>',
"pouches": '<path d="M12 6h24l-2 6 3 28q-13 4-26 0l3-28zM14 12h20M18 24q6-5 12 0t-12 8"/>',
"bottles": '<path d="M10 42V22q0-4 3-6V8h5v8q3 2 3 6v20zM27 42V22q0-4 3-6V8h5v8q3 2 3 6v20zM10 28h11M27 28h11"/>',
"retail": '<path d="M8 16h32v26H8zM8 16l6-9h20l6 9M24 7v9M16 30h16"/>',
"frames": '<path d="M7 7h34v34H7zM13 13h22v22H13zM13 31l7-8 5 5 4-4 6 7"/>',
"pallets": '<path d="M6 38h36M8 38v5M24 38v5M40 38v5M9 22h15v13H9zM24 22h15v13H24zM16 8h16v14H16z"/>',
"long": '<path d="M4 34 36 10l8 4-32 24zM4 34v5l8 4v-5M12 43l32-24v-5"/>',
}


def ver():
    """Changes whenever an asset changes, so browsers never mix old and new files."""
    files = sorted((ROOT / "assets").glob("*.*"))
    return hashlib.sha1(b"".join(f.read_bytes() for f in files)).hexdigest()[:8]


def client(c, up=""):
    return img("assets/clients/" + c.lower().replace(" ", "-") + ".webp", c, up)


def page(title, desc, body, path="", up="", ld=None, image="assets/img/strapping.webp", cls=""):
    ldtag = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    home, v = up + "index.html", VER
    mega = "".join(f'<div><h3>{label}</h3>' + "".join(f'<a href="{up}products/{m[0]}.html">{img(f"assets/img/{m[0]}.webp", "", up)}<span>{e(m[2])}</span></a>' for m in M if m[1] == k) + "</div>" for k, label in JOBS)
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}{image}">
<meta name="theme-color" content="#c4201d">
<link rel="icon" href="{up}assets/img/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..850&display=swap">
<link rel="stylesheet" href="{up}assets/style.css?v={v}">
{ldtag}
</head>
<body class="{cls}" data-up="{up}" data-wa="{WA}" data-email="{EMAIL}">
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap bar">
<a class="logo" href="{home}"><img src="{up}assets/img/logo.png" alt="Elite Pack India, home" width="640" height="181"></a>
<nav id="nav" aria-label="Main"><button type="button" class="megabtn" aria-expanded="false" aria-controls="mega">Machines</button><a href="{home}#finder">Find a machine</a><a href="{home}#industries">Industries</a><a href="{home}#about">About</a><a href="{home}#contact">Contact</a></nav>
<button type="button" class="ico" data-open="search" aria-label="Search machines"><svg viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg></button>
<a class="btn" href="{home}#contact">Get a quote</a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
</div><div id="mega" hidden><div class="wrap">{mega}</div></div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap"><div class="cols">
<div><b>Elite Pack India</b><p>{ADDRESS}</p><p>{HOURS}</p></div>
<div><a href="{home}#machines">All machines</a><a href="{home}#finder">Find a machine</a><a href="{home}#industries">Industries</a><a href="{home}#about">About us</a></div>
<div><a href="tel:{PHONE}">{PHONE_TEXT}</a><a href="https://wa.me/{WA}">WhatsApp</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div><small>© 2026 Elite Pack India. All rights reserved.</small></div></footer>
<div class="dock"><a href="tel:{PHONE}">Call now</a><a href="https://wa.me/{WA}">WhatsApp</a></div>
<aside class="tray" aria-label="Your shortlist" hidden><ul></ul><p aria-live="polite"></p><button type="button" class="btn line" data-open="compare">Compare</button><a class="btn" href="{home}#contact">Get a quote</a></aside>
<dialog id="search" aria-label="Search machines"><form method="dialog"><input type="search" id="q" placeholder="Try “pouch”, “pallet” or “bottle”" aria-label="Search machines" autocomplete="off"><button class="ico" aria-label="Close search">✕</button></form><div class="results" aria-live="polite"></div></dialog>
<dialog id="compare" aria-label="Compare machines"><form method="dialog"><h2>Compare machines</h2><button class="ico" aria-label="Close comparison">✕</button></form><div class="cmp"></div></dialog>
<script src="{up}assets/data.js?v={v}" defer></script>
<script src="{up}assets/site.js?v={v}" defer></script>
</body>
</html>
"""


def pick(slug):
    return f'<button type="button" class="pick" data-pick="{slug}" aria-pressed="false">Add to shortlist</button>'


def card(m, up=""):
    slug, job, name, line = m[:4]
    return f'<article class="card" data-job="{job}"><figure>{img(f"assets/img/{slug}.webp", "", up)}</figure><h3><a href="{up}products/{slug}.html">{e(name)}</a></h3><p>{e(line)}</p>{pick(slug)}</article>'


def home():
    jobs = '<button type="button" data-job="all" aria-pressed="true">All ' + str(len(M)) + '</button>' + "".join(f'<button type="button" data-job="{k}" aria-pressed="false">{v}</button>' for k, v in JOBS)
    stations = "".join(f'<button type="button" data-station="{k}" data-machine="{slug}" aria-pressed="false"><b>{label}</b><span>{text}</span></button>' for k, label, text, slug in LINE)
    packs = "".join(f'<button type="button" data-pack="{i}" aria-pressed="{str(not i).lower()}"><svg viewBox="0 0 48 48" aria-hidden="true">{ICON[k]}</svg>{label}</button>' for i, (k, label, _) in enumerate(PACK))
    first = BY[PACK[0][2][0][0]]
    inds = "".join(f'<button type="button" role="tab" id="it{i}" aria-controls="ip{i}" aria-selected="{str(not i).lower()}" tabindex="{0 if not i else -1}">{n}</button>' for i, (n, *_r) in enumerate(INDUSTRIES))
    panels = "".join(f'<div role="tabpanel" id="ip{i}" aria-labelledby="it{i}"{" hidden" if i else ""}><p class="big">{t}</p><div class="trio">' + "".join(f'<a href="products/{x}.html">{img(f"assets/img/{x}.webp", "")}<span>{e(BY[x][2])}</span></a>' for x in ms) + '</div><p class="worked">Clients in this field</p><ul class="logos">' + "".join(f"<li>{client(c)}</li>" for c in cs) + "</ul></div>" for i, (n, t, ms, cs) in enumerate(INDUSTRIES))
    run = "".join(f"<li>{client(c)}</li>" for c in CLIENTS)
    quotes = "".join(f'<blockquote{" hidden" if i else ""}><p>“{e(q)}”</p></blockquote>' for i, (q, n) in enumerate(QUOTES))
    names = "".join(f'<button type="button" data-quote="{i}" aria-pressed="{str(not i).lower()}">{n}</button>' for i, (q, n) in enumerate(QUOTES))
    opts = "".join(f'<option value="{m[0]}">{e(m[2])}</option>' for m in M)
    body = f"""<section class="hero" id="line">
<div class="stage"><div class="nogl" hidden>{img("assets/img/strapping.webp", "Fully automatic strapping machine", lazy=False)}</div></div>
<div class="wrap txt"><h1>Packaging machines that finish the job</h1>
<p>We design, build and support the machines at the end of your line, from our base in New Delhi.</p>
<div class="btns"><a class="btn inv" href="#finder">Find your machine</a><a class="btn ghost" href="#contact">Get a quote</a></div></div>
<div class="wrap ctrl"><div class="play"><button type="button" id="play" aria-label="Pause the line"><svg viewBox="0 0 24 24"><path class="pa" d="M7 5h4v14H7zM14 5h4v14h-4z"/><path class="pl" d="M7 4v16l13-8z"/></svg></button>
<input type="range" id="scrub" min="0" max="1000" value="0" aria-label="Move the box along the line"><a id="seeit" href="#machines" hidden></a><button type="button" id="whole" hidden>Whole line</button></div>
<div class="stations" role="group" aria-label="Zoom in on a machine">{stations}</div></div>
</section>
<section class="run" aria-label="Companies we have worked with"><div class="belt"><ul>{run}</ul><ul aria-hidden="true">{run}</ul></div></section>
<section class="finder" id="finder"><div class="wrap">
<h2>What are you packing?</h2>
<div class="packs" role="group" aria-label="Choose what you pack">{packs}</div>
<div class="match" aria-live="polite"><figure>{img(f"assets/img/{first[0]}.webp", first[2])}</figure><div class="say"><h3>{e(first[2])}</h3><p>{e(PACK[0][2][0][1])}</p><div class="btns"><a class="btn" href="products/{first[0]}.html">See this machine</a>{pick(first[0])}</div><div class="alts"></div></div></div>
</div></section>
<section id="machines"><div class="wrap">
<div class="top"><h2>All our machines</h2><div class="jobs" role="group" aria-label="Filter machines by job">{jobs}</div></div>
<div class="grid">{"".join(card(m) for m in M)}<a class="card ask" href="#contact"><h3>Need something different?</h3><p>We also build customised machines around your product, requirements and budget.</p><span>Tell us what you need</span></a></div>
</div></section>
<section class="inds" id="industries"><div class="wrap"><h2>Built around your industry</h2>
<div class="split"><div role="tablist" aria-label="Industries" aria-orientation="vertical">{inds}</div><div>{panels}</div></div></div></section>
<section class="about" id="about"><div class="wrap">
<div class="yrs"><b>25+</b><span>years of experience</span></div>
<div><h2>One team, from first call to spare parts</h2><p>We started out designing and manufacturing small packaging machines. Today we build automated machinery for the whole end of the line, with design, build and technical support all handled in house.</p></div>
<ol><li><h3>Tell us what you pack</h3><p>We start with your ideas, requirements and budget.</p></li><li><h3>Choose the machine</h3><p>Pick a standard model, or have one customised.</p></li><li><h3>Get it installed</h3><p>Our team helps you right through to installation.</p></li><li><h3>Keep it running</h3><p>After-sales support handles spares and technical issues.</p></li></ol>
</div></section>
<section class="quotes"><div class="wrap"><h2>What customers say</h2><div class="qs">{quotes}</div><div class="names" role="group" aria-label="Choose a customer">{names}</div></div></section>
<section class="contact" id="contact"><div class="wrap">
<div><h2>Tell us what you pack</h2>
<dl class="info"><div><dt>Phone and WhatsApp</dt><dd><a href="tel:{PHONE}">{PHONE_TEXT}</a></dd></div><div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div><div><dt>Address</dt><dd>{ADDRESS}</dd></div></dl>
<iframe src="{e(MAP)}" title="Map showing Elite Pack India in Uttam Nagar, New Delhi" loading="lazy"></iframe></div>
<form id="enquiry">
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Phone number<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Machines you want a quote for<select id="addmachine"><option value="">Add a machine</option>{opts}</select></label>
<ul class="chips" aria-label="Machines in this enquiry"></ul>
<label>What do you pack, and how much? (optional)<textarea name="message" rows="4"></textarea></label>
<div class="btns"><button class="btn" value="whatsapp">Send on WhatsApp</button><button class="btn line" value="email">Send by email</button></div>
<p class="note">WhatsApp or your email app opens with the message written. You press send there.</p>
</form></div></section>
<script type="module">
const stage = document.querySelector('.stage');
try {{
  const {{ createLine }} = await import('./assets/line3d.js?v={VER}');
  window.startLine(createLine, stage);
}} catch (err) {{ console.warn('3D view unavailable', err); document.querySelector('.nogl').hidden = false; document.body.classList.add('flat'); }}
</script>"""
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Elite Pack India", "url": URL, "image": URL + "assets/img/logo.png", "telephone": PHONE, "email": EMAIL,
          "address": {"@type": "PostalAddress", "streetAddress": "B-10/A, Shish Ram Park, Uttam Nagar", "addressLocality": "New Delhi", "postalCode": "110059", "addressCountry": "IN"}}
    return page("Elite Pack India | Packaging machine manufacturer in New Delhi", "Manufacturer and supplier of strapping, carton taping, vacuum packing, band sealing, shrink and stretch wrapping machines in New Delhi.", body, ld=ld, cls="home")


def product(m):
    slug, job, name, line, desc, points = m
    up = "../"
    best, how, _ = MORE[slug]
    related = ([x for x in M if x[1] == job and x != m] + [x for x in M if x[1] != job])[:4]
    i = M.index(m)
    prev, nxt = M[i - 1], M[(i + 1) % len(M)]
    station = next((k for k, _l, _t, s in LINE if s == slug), None)
    live = f'<a class="see" href="../index.html?station={station}">Watch this step in 3D</a>' if station else ""
    variant = ""
    if slug in ("strapping", "taping"):
        variant = f'<section><div class="wrap variant">{img("assets/img/combo-strapping.webp", "Combined carton taping and strapping machine", up)}<div><h2>Tape and strap together</h2><p>We also supply a combo taping and strapping machine, plus belt and roller conveyors to connect your line.</p></div></div></section>'
    body = f"""<section class="detail"><div class="wrap">
<div class="shot" data-zoom>{img(f"assets/img/{slug}.webp", name, up, False)}</div>
<div><p class="crumb"><a href="../index.html#machines">All machines</a></p><h1>{e(name)}</h1><p class="lead">{e(desc)}</p>
<dl><div><dt>Best for</dt><dd>{best}</dd></div><div><dt>How it works</dt><dd>{how}</dd></div></dl>
<div class="btns"><a class="btn" href="../index.html?add={slug}#contact">Get a quote</a>{pick(slug)}</div>{live}</div></div></section>
<section class="facts"><div class="wrap"><h2>{"What it wraps" if slug == "horizontal" else "What you get"}</h2><ul>{"".join(f"<li>{e(p)}</li>" for p in points)}</ul></div></section>
{variant}
<section><div class="wrap"><h2 class="gap">Machines that work alongside it</h2><div class="grid">{"".join(card(x, up) for x in related)}</div>
<nav class="pn" aria-label="More machines"><a href="{prev[0]}.html">← {e(prev[2])}</a><a href="{nxt[0]}.html">{e(nxt[2])} →</a></nav></div></section>"""
    return page(f"{name} | Elite Pack India", f"{desc} Manufactured and supplied by Elite Pack India, New Delhi."[:300], body, f"products/{slug}.html", up, image=f"assets/img/{slug}.webp", cls="prod")


data = {"machines": {m[0]: {"name": m[2], "line": m[3], "job": dict(JOBS)[m[1]], "points": m[5], "best": MORE[m[0]][0], "how": MORE[m[0]][1], "words": MORE[m[0]][2]} for m in M}, "pack": [p[2] for p in PACK]}
(ROOT / "assets/data.js").write_text("// Made by build.py\nwindow.ELITE = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
VER = ver()
(ROOT / "index.html").write_text(home(), encoding="utf-8")
for m in M:
    (ROOT / "products" / f"{m[0]}.html").write_text(product(m), encoding="utf-8")
urls = [URL] + [f"{URL}products/{m[0]}.html" for m in M]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n")
(ROOT / ".nojekyll").touch()
print(f"Built {len(urls)} pages")
