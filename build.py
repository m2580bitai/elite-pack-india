#!/usr/bin/env python3
"""Builds the Elite Pack India site. Edit the content below, then run: python3 build.py"""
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

JOBS = [("strap", "Strap boxes"), ("tape", "Tape cartons"), ("seal", "Seal pouches"), ("shrink", "Shrink wrap"), ("stretch", "Stretch wrap")]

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


def size(path):
    """Width and height of a .webp file, so pages do not jump while loading."""
    b = (ROOT / path).read_bytes()
    if b[12:16] == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF


def img(path, alt, up="", lazy=True):
    w, h = size(path)
    return f'<img src="{up}{path}" alt="{e(alt)}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}>'


def page(title, desc, body, path="", up="", ld=None, image="assets/img/hero.webp"):
    ldtag = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    home = up + "index.html"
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..112,400..800&display=swap">
<link rel="stylesheet" href="{up}assets/style.css">
{ldtag}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap bar">
<a class="logo" href="{home}"><img src="{up}assets/img/logo.png" alt="Elite Pack India, home" width="640" height="181"></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><a href="{home}#machines">Machines</a><a href="{home}#about">About</a><a href="{home}#clients">Clients</a><a href="{home}#contact">Contact</a></nav>
<a class="btn" href="tel:{PHONE}">Call {PHONE_TEXT}</a>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap"><div class="cols">
<div><b>Elite Pack India</b><p>{ADDRESS}</p></div>
<div><a href="{home}#machines">All machines</a><a href="{home}#about">About us</a><a href="{home}#contact">Send an enquiry</a></div>
<div><a href="tel:{PHONE}">{PHONE_TEXT}</a><a href="https://wa.me/{WA}">WhatsApp</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div><small>© 2026 Elite Pack India. All rights reserved.</small></div></footer>
<div class="dock"><a href="tel:{PHONE}">Call now</a><a href="https://wa.me/{WA}">WhatsApp</a></div>
<script src="{up}assets/site.js" defer></script>
</body>
</html>
"""


def card(m, up=""):
    slug, job, name, line = m[:4]
    return f'<a class="card" data-job="{job}" href="{up}products/{slug}.html"><figure>{img(f"assets/img/{slug}.webp", name, up)}</figure><div><h3>{e(name)}</h3><p>{e(line)}</p></div></a>'


def home():
    jobs = '<button type="button" data-job="all" aria-pressed="true">All machines</button>' + "".join(
        f'<button type="button" data-job="{k}" aria-pressed="false">{v}</button>' for k, v in JOBS)
    opts = "".join(f"<option>{e(m[2])}</option>" for m in M)
    logos = "".join(f'<li>{img("assets/clients/" + c.lower().replace(" ", "-") + ".webp", c)}</li>' for c in CLIENTS)
    quotes = "".join(f"<blockquote><p>“{e(q)}”</p><footer>{e(n)}</footer></blockquote>" for q, n in QUOTES)
    body = f"""<section class="hero"><div class="wrap">
<div class="txt"><h1>Packaging machines for the end of your line</h1>
<p class="lead">Elite Pack India manufactures and supplies machines that strap, tape, seal and wrap. Design, build and technical support are all handled in house.</p>
<div class="btns"><a class="btn" href="#contact">Get a quote</a><a class="btn alt" href="#machines">See the machines</a></div></div>
{img("assets/img/hero.webp", "Fully automatic strapping machine with a red arch and strap reel", lazy=False)}
</div></section>
<section id="machines"><div class="wrap">
<div class="top"><h2>What do you need to pack?</h2><p class="lead">Pick a job to see the machines that do it. Standard and customised machines are both available.</p></div>
<div class="jobs" role="group" aria-label="Filter machines by job">{jobs}</div>
<div class="grid">{"".join(card(m) for m in M)}</div>
</div></section>
<section class="about" id="about"><div class="wrap">
<div><h2>From small packaging machines to the whole end of the line</h2><div class="yrs">25+</div><p>years of experience</p></div>
<div><p>We began by designing and manufacturing small packaging machines. Today we make and supply automated end-of-line machinery, and our team stays with you from the first enquiry through to installation.</p>
<ol class="steps">
<li><div><h3>Tell us what you pack</h3><p>We start with your ideas, requirements and budget.</p></div></li>
<li><div><h3>Choose standard or customised</h3><p>We help you find the right machine for the job.</p></div></li>
<li><div><h3>Get it installed</h3><p>Our team assists you through to installation.</p></div></li>
<li><div><h3>Keep it running</h3><p>After-sales support provides spares and helps with technical issues.</p></div></li>
</ol></div></div></section>
<section id="clients"><div class="wrap"><h2>Companies we have worked with</h2><ul class="logos">{logos}</ul></div></section>
<section class="quotes"><div class="wrap"><h2>What customers say</h2><div class="qs">{quotes}</div></div></section>
<section class="contact" id="contact"><div class="wrap">
<div><h2>Talk to us about your packaging</h2>
<dl class="info"><div><dt>Phone and WhatsApp</dt><dd><a href="tel:{PHONE}">{PHONE_TEXT}</a></dd></div><div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div><div><dt>Address</dt><dd>{ADDRESS}</dd></div><div><dt>Hours</dt><dd>{HOURS}</dd></div></dl>
<iframe src="{e(MAP)}" title="Map showing Elite Pack India in Uttam Nagar, New Delhi" loading="lazy"></iframe></div>
<form id="enquiry" data-wa="{WA}" data-email="{EMAIL}">
<h3>Send an enquiry</h3>
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Phone number<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Machine<select name="machine"><option>Not sure yet</option>{opts}</select></label>
<label>What do you pack, and how much? (optional)<textarea name="message" rows="4"></textarea></label>
<div class="btns"><button class="btn" value="whatsapp">Send on WhatsApp</button><button class="btn alt" value="email">Send by email</button></div>
<p class="note">This opens WhatsApp or your email app with the message written. You press send there.</p>
</form></div></section>"""
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Elite Pack India", "url": URL, "image": URL + "assets/img/logo.png", "telephone": PHONE, "email": EMAIL,
          "address": {"@type": "PostalAddress", "streetAddress": "B-10/A, Shish Ram Park, Uttam Nagar", "addressLocality": "New Delhi", "postalCode": "110059", "addressCountry": "IN"}}
    return page("Elite Pack India | Packaging machine manufacturer in New Delhi", "Manufacturer and supplier of strapping, carton taping, vacuum packing, band sealing, shrink and stretch wrapping machines in New Delhi.", body, ld=ld)


def product(m):
    slug, job, name, line, desc, points = m
    up = "../"
    related = [x for x in M if x[1] == job and x != m]
    related = (related + [x for x in M if x[1] != job])[:4]
    variant = ""
    if slug in ("strapping", "taping"):
        variant = f'<section><div class="wrap variant">{img("assets/img/combo-strapping.webp", "Combined carton taping and strapping machine", up)}<div><h2>Tape and strap in one pass</h2><p class="lead" style="margin-top:16px">We also supply a combo taping and strapping machine, plus belt and roller conveyors to connect your line.</p></div></div></section>'
    ask = quote(f"Hello, I would like a quote for the {name}.")
    body = f"""<div class="wrap"><p class="crumb"><a href="../index.html#machines">All machines</a> / {e(name)}</p>
<div class="detail"><div class="shot">{img(f"assets/img/{slug}.webp", name, up, False)}</div>
<div><h1>{e(name)}</h1><p class="lead">{e(desc)}</p>
<div class="btns"><a class="btn" href="../index.html?machine={quote(name)}#contact">Get a quote</a><a class="btn alt" href="https://wa.me/{WA}?text={ask}">Ask on WhatsApp</a></div></div></div></div>
<section class="facts"><div class="wrap"><h2>{"What it wraps" if slug == "horizontal" else "Key points"}</h2><ul>{"".join(f"<li>{e(p)}</li>" for p in points)}</ul></div></section>
{variant}
<section><div class="wrap"><h2 style="margin-bottom:32px">Other machines</h2><div class="grid">{"".join(card(x, up) for x in related)}</div></div></section>"""
    return page(f"{name} | Elite Pack India", f"{desc} Manufactured and supplied by Elite Pack India, New Delhi."[:300], body, f"products/{slug}.html", up, image=f"assets/img/{slug}.webp")


(ROOT / "index.html").write_text(home(), encoding="utf-8")
for m in M:
    (ROOT / "products" / f"{m[0]}.html").write_text(product(m), encoding="utf-8")
urls = [URL] + [f"{URL}products/{m[0]}.html" for m in M]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n")
(ROOT / ".nojekyll").touch()
print(f"Built {len(urls)} pages")
