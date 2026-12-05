#!/usr/bin/env python3
"""Builds the static restaurant website into OUT_DIR. Edit INFO and MENU, then re-run."""
import html, os, sys

OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "out"

INFO = {
    "name": "Hotel Kalinga",
    "legal_name": "Hotel Kalinga",
    "street": "Railway Station Road, Balaji Nagar",
    "city": "Vizianagaram",
    "state": "Andhra Pradesh",
    "pin": "535001",
    "email": "hotelkalinga.vzm@gmail.com",
    "phone": "",  # e.g. "+91 98xxxxxxxx"
    "hours": "Open every day, 6:00 AM to 11:00 PM",
    "updated": "5 December 2026",
}

V, N = "veg", "nonveg"
MENU = [
    ("Tiffins", [
        (None, V, [("Idli (2 pieces)", 30), ("Vada (2 pieces)", 35), ("Masala Dosa", 50),
                   ("Ghee Karam Dosa", 60), ("Puri (2 pieces)", 45), ("Onion Pesarattu", 50)]),
    ]),
    ("Starters", [
        ("Veg", V, [("Paneer 65", 220)]),
        ("Non-veg", N, [("Chicken 65", 250), ("Chilli Chicken", 250), ("Chicken Lollipop (5 pieces)", 250)]),
    ]),
    ("Biryani", [
        ("Veg", V, [("Paneer Biryani", 200)]),
        ("Non-veg", N, [("Chicken Dum Biryani", 170), ("Chicken Boneless Biryani", 240), ("Prawns Biryani", 310)]),
    ]),
    ("Curries", [
        ("Veg", V, [("Paneer Butter Masala", 160)]),
        ("Non-veg", N, [("Butter Chicken (250 g)", 220)]),
    ]),
    ("Meals", [
        ("Veg", V, [("Veg Full Meals", 100)]),
        ("Non-veg", N, [("Chicken Curry Meals", 220), ("Fish Curry Meals", 170), ("Mutton Curry Meals", 380)]),
    ]),
]

e = html.escape
I = INFO
ADDRESS_LINES = [I["legal_name"], I["street"], f'{I["city"]}, {I["state"]} {I["pin"]}', "India"]
ADDRESS_ONE = ", ".join([I["street"], I["city"], I["state"], I["pin"], "India"])

NAV = [("index.html", "Home"), ("menu.html", "Menu"), ("contact.html", "Contact Us")]
POLICIES = [
    ("terms.html", "Terms & Conditions"), ("privacy.html", "Privacy Policy"),
    ("refund.html", "Refund & Cancellation"), ("shipping.html", "Shipping & Delivery"),
    ("contact.html", "Contact Us"),
]


def contact_bits():
    bits = [f'<a href="mailto:{e(I["email"])}">{e(I["email"])}</a>']
    if I["phone"]:
        tel = I["phone"].replace(" ", "")
        bits.insert(0, f'<a href="tel:{e(tel)}">{e(I["phone"])}</a>')
    return bits


def page(fname, title, body, desc=""):
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{e(t)}</a>' for h, t in NAV
    )
    pol = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in POLICIES)
    full_title = I["name"] if fname == "index.html" else f'{title} | {I["name"]}'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc or f'{I["name"]}, a restaurant in {I["city"]}, {I["state"]}.')}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="index.html">{e(I["name"])}</a>
    <nav class="main-nav">{nav}</nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="foot-name">{e(I["name"])}</p>
      <p>{"<br>".join(e(x) for x in ADDRESS_LINES[1:])}</p>
      <p>{"<br>".join(contact_bits())}</p>
    </div>
    <div>
      <p class="foot-head">Policies</p>
      <ul class="foot-links">{pol}</ul>
    </div>
  </div>
  <div class="wrap copyright">&copy; 2026 {e(I["legal_name"])}. All rights reserved.</div>
</footer>
</body>
</html>
"""


def policy(fname, title, sections):
    body = f'<article class="doc"><h1>{e(title)}</h1><p class="muted">Last updated: {e(I["updated"])}</p>\n'
    for h, paras in sections:
        body += f"<h2>{e(h)}</h2>\n" + "".join(
            p if p.startswith("<") else f"<p>{p}</p>\n" for p in paras
        )
    body += "</article>"
    return page(fname, title, body)


def contact_line():
    parts = [f'email <a href="mailto:{e(I["email"])}">{e(I["email"])}</a>']
    if I["phone"]:
        parts.append(f'call {e(I["phone"])}')
    return " or ".join(parts)


def build():
    os.makedirs(OUT_DIR, exist_ok=True)
    n, legal = e(I["name"]), e(I["legal_name"])
    pages = {}

    # Home
    highlights = ["Masala Dosa", "Chicken Dum Biryani", "Paneer Butter Masala", "Veg Full Meals",
                  "Chicken 65", "Fish Curry Meals"]
    prices = {name: p for _, subs in MENU for _, _, items in subs for name, p in items}
    hl = "".join(f'<li><span>{e(h)}</span><span class="price">&#8377;{prices[h]}</span></li>' for h in highlights)
    pages["index.html"] = page("index.html", "Home", f"""
<section class="hero">
  <h1>{n}</h1>
  <p class="lead">South Indian tiffins, biryani, meals and curries, cooked fresh every day in {e(I["city"])}.</p>
  <p class="hero-meta">{e(I["hours"])} &middot; Dine-in, takeaway and free delivery within 1 km</p>
  <p><a class="btn" href="menu.html">See the menu</a> <a class="btn ghost" href="contact.html">Find us</a></p>
</section>
<section class="grid-2">
  <div class="card">
    <h2>About us</h2>
    <p>{n} is a restaurant on Railway Station Road, Vizianagaram. We serve breakfast tiffins
    from early morning, then veg and non-veg meals, biryani, pulao, starters and curries through the day.</p>
    <p>Eat in, take away from our counter, or get free home delivery within 1 km of the restaurant. We accept cash, cards and UPI.</p>
  </div>
  <div class="card">
    <h2>Popular dishes</h2>
    <ul class="price-list">{hl}</ul>
    <p><a href="menu.html">Full menu &rarr;</a></p>
  </div>
</section>
<section class="card">
  <h2>Visit us</h2>
  <p>{"<br>".join(e(x) for x in ADDRESS_LINES[1:])}</p>
  <p>{e(I["hours"])}</p>
  <p>{"<br>".join(contact_bits())}</p>
</section>""")

    # Menu
    toc = "".join(f'<a href="#{s.lower().replace(" ", "-")}">{e(s)}</a>' for s, _ in MENU)
    secs = ""
    for sec, subs in MENU:
        secs += f'<section class="menu-sec" id="{sec.lower().replace(" ", "-")}"><h2>{e(sec)}</h2>'
        for sub, kind, items in subs:
            if sub:
                secs += f"<h3>{e(sub)}</h3>"
            secs += '<ul class="price-list">'
            for name, p in items:
                label = "Veg" if kind == V else "Non-veg"
                secs += (f'<li><span><i class="mark {kind}" title="{label}" aria-label="{label}"></i>'
                         f'{e(name)}</span><span class="price">&#8377;{p}</span></li>')
            secs += "</ul>"
        secs += "</section>"
    pages["menu.html"] = page("menu.html", "Menu", f"""
<h1>Menu</h1>
<p class="muted">A selection of our dishes. Ask at the restaurant for the full menu. All prices are in Indian Rupees (&#8377;). GST is charged extra where applicable. Prices may change
without notice; the price on your bill at the time of ordering applies.
<span class="legend"><i class="mark veg"></i> Veg <i class="mark nonveg"></i> Non-veg</span></p>
<nav class="menu-toc">{toc}</nav>
<div class="menu-grid">{secs}</div>""", f"Menu and prices at {I['name']}, {I['city']}.")

    # Contact
    phone_row = (f'<dt>Phone</dt><dd><a href="tel:{e(I["phone"].replace(" ", ""))}">{e(I["phone"])}</a></dd>'
                 if I["phone"] else "")
    pages["contact.html"] = page("contact.html", "Contact Us", f"""
<article class="doc">
<h1>Contact Us</h1>
<p>For questions about orders, payments, refunds or anything else, reach us using the details below.
We reply to emails within 2 working days.</p>
<dl class="contact-list">
  <dt>Business name</dt><dd>{legal}</dd>
  <dt>Address</dt><dd>{"<br>".join(e(x) for x in ADDRESS_LINES[1:])}</dd>
  {phone_row}
  <dt>Email</dt><dd><a href="mailto:{e(I["email"])}">{e(I["email"])}</a></dd>
  <dt>Hours</dt><dd>{e(I["hours"])}</dd>
</dl>
</article>""")

    # Policies
    pages["terms.html"] = policy("terms.html", "Terms & Conditions", [
        ("About these terms", [
            f"This website is run by {legal}, {e(ADDRESS_ONE)} (\"we\", \"us\"). By using this website, "
            "eating at our restaurant or paying us online, you agree to these terms."]),
        ("Our service", [
            "We sell freshly cooked food for dining in at our restaurant, for takeaway or parcel "
            "collected at our counter, and for home delivery within 1 km of the restaurant.",
            "This website shows our menu, prices and policies. Dine-in and takeaway orders are placed in "
            "person. Delivery orders are placed by phone or message using the details on our Contact Us page."]),
        ("Delivery orders", [
            "Delivery is free for addresses within 1 km (by road) of the restaurant. We do not deliver "
            "further than 1 km. There is no minimum order value.",
            "Please give a correct, complete address and a phone number we can reach. If we cannot reach "
            "you or the address is outside our delivery area, we may cancel the order and refund any amount paid.",
            "Delivery orders can be paid online (UPI or card) when ordering, or in cash when the food arrives. "
            "Full details are in our <a href=\"shipping.html\">Shipping & Delivery Policy</a>."]),
        ("Prices and payment", [
            "All prices are in Indian Rupees. Menu prices do not include GST; GST is added to the bill "
            "where applicable. The bill total is rounded to the nearest rupee.",
            "We accept cash, debit and credit cards, and UPI. Online payments are processed by our payment "
            "partner (such as PhonePe). We never see or store your card details or UPI PIN.",
            "Prices and availability may change without notice. The price on your bill at the time of ordering applies."]),
        ("Your order", [
            "Please check your order and your bill before paying. If something is wrong, tell our staff before "
            "you leave so we can correct it.",
            "Takeaway and parcel orders are paid for when ordered. A packing charge may apply to takeaway, "
            "parcel and delivery orders."]),
        ("Food and allergies", [
            "Our kitchen handles milk, nuts, gluten, eggs, fish, shellfish and other common allergens. "
            "Please tell our staff about any allergy before ordering. We cannot guarantee that any dish is "
            "free of allergens.",
            "Items are marked veg or non-veg on our menu. Veg and non-veg food are prepared in the same kitchen."]),
        ("Limitation of liability", [
            "We take care to serve safe, good quality food. To the extent the law allows, our liability for any "
            "order is limited to the amount you paid for it."]),
        ("Governing law", [
            f"These terms are governed by the laws of India. Any dispute is subject to the courts at "
            f"{e(I['city'])}, {e(I['state'])}."]),
        ("Contact", [f"For questions about these terms, {contact_line()}."]),
    ])
    pages["privacy.html"] = policy("privacy.html", "Privacy Policy", [
        ("Who we are", [f"{legal}, {e(ADDRESS_ONE)}. This policy explains what personal information we "
                        "collect and how we use it."]),
        ("What we collect", [
            "<ul><li>Details of your order and bill, and how you paid (cash, card or UPI).</li>"
            "<li>For online payments, a payment reference from our payment partner confirming the payment.</li>"
            "<li>For delivery orders, your name, phone number and delivery address, used only to deliver your order.</li><li>Your name, phone number or email if you give them to us, for example when you contact us.</li></ul>"]),
        ("What we do not collect", [
            "We do not collect or store card numbers, CVV, UPI PIN or bank login details. Card and UPI payments "
            "are handled entirely by our payment partner under its own privacy policy.",
            "This website does not use cookies, analytics or tracking, and has no forms that collect your data."]),
        ("How we use it", [
            "We use this information only to prepare and deliver your order, issue your bill, confirm payments, handle "
            "refunds, keep the accounts and tax records the law requires, and reply to you."]),
        ("Sharing", [
            "We do not sell or rent your information. We share it only with our payment partner to process a "
            "payment or refund, or with authorities when the law requires it. We do not use your phone number "
            "or address for marketing."]),
        ("Storage and security", [
            "Order and billing records are kept on our own computer at the restaurant and for as long as tax "
            "law requires. Access is limited to our staff with a login."]),
        ("Your choices", [f"To ask what information we hold about you, or to have it corrected, {contact_line()}."]),
        ("Changes", ["We may update this policy. The date at the top shows the latest version."]),
    ])
    pages["refund.html"] = policy("refund.html", "Refund & Cancellation Policy", [
        ("Cancelling an order", [
            "You can cancel any item before our kitchen starts preparing it. Tell our staff at your table or "
            "at the counter, or call us for a delivery order. Cancelled items are removed from your bill, "
            "and any amount already paid for them is refunded in full.",
            "Once food has been prepared, it cannot be cancelled, because it cannot be resold."]),
        ("Problems with your food", [
            "If a dish is wrong, missing, or not up to standard, tell our staff while you are at the restaurant "
            "or when you collect your parcel. We will replace the dish or remove it from your bill.",
            "For delivery orders, check your food when it arrives. If an item is missing, wrong or spoilt, "
            "tell the delivery person or call us within 1 hour of delivery. We will send the correct item "
            "or refund that item."]),
        ("Orders we cannot deliver", [
            "If we cannot deliver your order, for example because the address is outside 1 km or the kitchen "
            "cannot prepare it, we will tell you and refund the full amount you paid.",
            "If we cannot reach you at the address or phone number given, and the food has been prepared, "
            "the order cannot be refunded."]),
        ("Refunds", [
            "If you paid for an item that was cancelled before preparation, not served or delivered, or charged by mistake "
            "(including a duplicate payment), we will refund that amount.",
            "Cash payments are refunded in cash at the counter. Card and UPI payments are refunded to the same "
            "card, bank account or UPI ID used to pay, through our payment partner.",
            "We start card and UPI refunds within 2 working days of approving them. The money usually reaches "
            "your account within 5 to 7 working days, depending on your bank."]),
        ("Failed or duplicate payments", [
            "If money was taken from your account but the payment failed, or you were charged twice, show us "
            f"the transaction reference or {contact_line()}. Amounts that our payment partner reverses "
            "automatically are usually returned within 5 to 7 working days."]),
        ("How to ask for a refund", [f"Speak to our counter staff, or {contact_line()} with your bill number, "
                                     "date and payment reference."]),
    ])
    pages["shipping.html"] = policy("shipping.html", "Shipping & Delivery Policy", [
        ("What we deliver", [
            f"{n} delivers freshly cooked food only. We do not ship products by post or courier, "
            "and we do not deliver outside our local delivery area."]),
        ("Delivery area and charges", [
            "We deliver to addresses within 1 km (by road) of the restaurant. Delivery within this area "
            "is <strong>free</strong>. There is no minimum order value.",
            "We cannot deliver to addresses more than 1 km away. You are welcome to order takeaway from our counter instead."]),
        ("How to order for delivery", [
            f"Place your order by phone or message using the details on our <a href=\"contact.html\">Contact Us</a> "
            "page. Tell us your name, phone number, full address with a landmark, and the dishes you want. "
            "We confirm the order, the total and the expected delivery time before we start cooking."]),
        ("Delivery hours and time", [
            f"We take delivery orders while we are open ({e(I['hours'])}). The last delivery order is taken "
            "30 minutes before closing.",
            "Most orders are delivered within 30 to 45 minutes of confirmation. At busy times, or in heavy "
            "rain, it may take longer; we will call you if there is a delay."]),
        ("Payment for delivery orders", [
            "You can pay online by UPI or card when ordering, or in cash when the food arrives. "
            "Prices are the same as our menu prices plus GST where applicable; a packing charge may apply."]),
        ("If delivery fails", [
            "If the address is wrong or nobody answers the phone when our delivery person arrives, we will "
            "try to call you. If we still cannot reach you, the order will be taken back and cannot be refunded "
            "once the food is prepared. See our <a href=\"refund.html\">Refund & Cancellation Policy</a>."]),
        ("Takeaway and parcel", [
            "Takeaway and parcel orders are placed and paid for at our counter. You receive a token slip; "
            "collect your food at the counter when your token is called, usually within 10 to 30 minutes."]),
        ("Dine-in", ["Food ordered at your table is served to you at the table."]),
        ("Restaurant address", [f"{legal}, {e(ADDRESS_ONE)}."]),
        ("Questions", [f"For any question about your order, {contact_line()}."]),
    ])

    for fn, content in pages.items():
        with open(os.path.join(OUT_DIR, fn), "w", encoding="utf-8") as f:
            f.write(content)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.css")) as src, \
            open(os.path.join(OUT_DIR, "style.css"), "w") as dst:
        dst.write(src.read())
    open(os.path.join(OUT_DIR, ".nojekyll"), "w").close()
    print("built", len(pages), "pages into", OUT_DIR)


build()
