import json
HT_CORE = "#websitemaderight #smallbusinessindia #websitedesign #localbusiness #madeinindia"
def P(id, when, pillar, slides, caption, tags):
    return dict(id=id, when=when, pillar=pillar, slides=slides, caption=caption.strip()+"\n\n"+tags+" "+HT_CORE, status="pending")
posts = [
P("w1-01","Mon 21 Dec, 8:00 AM IST","Showcase",[dict(t="showcase",tag="Jewellery",title="Every piece,",accent="one tap away.",body="Customers tap any necklace and WhatsApp opens with that exact piece. No more \u201cprice please?\u201d in your DMs.",site="Aurelle Jewellers",shot="aurelle")],
"""Your jewellery deserves more than a crowded Instagram grid. \u2728

We built Aurelle, a sample jeweller's website, to show what's possible: collections for bridal, kundan, polki and gold, zoomable photos, and a WhatsApp button on every piece. Your customer taps it and you get a message with the exact product and link.

Want to see your own shop like this? Send us your Instagram handle and we'll make a free homepage preview in 2 to 3 working days. No payment, no obligation.

\U0001F4F2 WhatsApp +91 94672 80004 or tap the link in bio.""","#jewellerybusiness #jewellerywebsite #kundanjewellery #jewellerystore"),
P("w1-02","Mon 21 Dec, 7:00 PM IST","Tips carousel",[
 dict(t="cover",tag="Tips",title="5 signs you've",accent="outgrown Instagram DMs.",body="Instagram is great for being found. It's hard work for selling. Here's when a website starts paying for itself."),
 dict(t="point",page="1 / 5",n="1",title="You answer \u201cprice?\u201d 20 times a day.",body="The same questions eat your evenings and customers wait for replies.",fix="a catalogue with prices, sizes and details answers them before they ask."),
 dict(t="point",page="2 / 5",n="2",title="Customers can't find older posts.",body="Your best products are buried 200 posts down the grid.",fix="categories and search let people browse everything you sell."),
 dict(t="point",page="3 / 5",n="3",title="Google doesn't know you exist.",body="People search \u201cboutique near me\u201d and find your competitor instead.",fix="a website with Google Maps and SEO puts you in local search."),
 dict(t="point",page="4 / 5",n="4",title="Orders live in screenshots.",body="Chats, payment screenshots and notes everywhere. Things slip.",fix="online orders or WhatsApp enquiries that arrive with product details."),
 dict(t="point",page="5 / 5",n="5",title="You look smaller than you are.",body="Buyers trust a business with a proper website more than a profile alone.",fix="a professional site you own, with your name and branding.",next="One more →"),
 dict(t="end",title="Sound familiar?",accent="Let's fix it.",body="See a free preview of your website, built from your Instagram, before you pay anything.")],
"""Ticked 2 or more? It might be time for a website. \U0001F447

Instagram helps people discover you. A website helps them buy from you, even when you're asleep.

Swipe through the 5 signs, then send us your Instagram handle. We'll build a free homepage preview so you can see the difference for yourself.

\U0001F4BE Save this for later and share it with a business friend who needs it.""","#instagramseller #instagrambusiness #onlinebusiness #smallbusinesstips"),
P("w1-03","Tue 22 Dec, 8:00 AM IST","Offer",[dict(t="big",tag="Free preview",kicker="Our promise",title="See your website",accent="before you pay.",body="Send your Instagram page, logo or a few photos. We'll design a personalised homepage preview in 2 to 3 working days. Free, with no obligation.")],
"""Most agencies ask for money first. We do it the other way round. \U0001F64C

1\uFE0F\u20E3 Send us your Instagram handle, logo or a few photos
2\uFE0F\u20E3 We design a homepage preview with your name and branding
3\uFE0F\u20E3 You decide. Love it? We build the full site. Not for you? You owe nothing.

Built personally by our small team. We can talk in English or Hindi.

\U0001F4F2 WhatsApp \u201cPREVIEW\u201d to +91 94672 80004""","#freewebsite #websitepreview #businesswebsite #digitalindia"),
P("w1-04","Tue 22 Dec, 7:00 PM IST","Showcase",[dict(t="showcase",tag="Boutique",title="Your Instagram,",accent="now a boutique.",body="Give followers one place to browse outfits by occasion, see every colour and order stitched to size.",site="The Drape Room, Jaipur",shot="drape")],
"""Wedding season is here, and your followers are looking for the perfect outfit. \U0001F49B

The Drape Room is a sample boutique website we built: shop by occasion (weddings, festive, everyday), product pages with colours and prices, and stitched-to-measure ordering. It's the kind of site that turns \u201cDM for price\u201d into real orders.

Run a boutique or clothing label? Get a free preview of your own website, built from your Instagram.

\U0001F4F2 WhatsApp +91 94672 80004""","#boutique #boutiqueowner #ethnicwear #fashionbusiness #boutiquewebsite"),
P("w1-05","Wed 23 Dec, 8:00 AM IST","Tip",[dict(t="list",tag="Quick tip",title="What your link in bio",accent="should do.",items=["Show what you sell, with prices","Open WhatsApp with the product name filled in","Show up when people search on Google","Work fast on any phone","Belong to you, not a platform"])],
"""Your link in bio is the most valuable link you have. Where does yours go? \U0001F517

If it's just a WhatsApp number or a list of links, you're making customers work hard to buy from you. A simple website does all five of these jobs at once.

We build them for small businesses starting at \u20B97,999 for the first year, hosting included.

Comment \u201cLINK\u201d and we'll tell you what we'd improve on your profile. \U0001F447""","#linkinbio #instagramtips #smallbusinessowner #socialmediatips"),
P("w1-06","Wed 23 Dec, 7:00 PM IST","Process",[dict(t="steps",tag="How it works",title="Online in",accent="four steps.",steps=[("Tell us about your business","Day 1. Share your logo, photos and details on WhatsApp."),("We build your preview","Days 2 to 3. Review your personalised homepage for free."),("We build your website","Pay 50% to start. Two rounds of revisions included."),("Approve and launch","Pay the balance only after you approve the finished site.")])],
"""\u201cGetting a website sounds complicated.\u201d We hear this a lot. It isn't, with us. \u2705

Here's exactly how it works, from first message to launch. Most business websites go live in 5 to 7 working days, catalogues in 7 to 10 and online stores in 10 to 15.

No technical knowledge needed. We handle the design, hosting and setup, and show you how to update it.

\U0001F4F2 Start with a WhatsApp to +91 94672 80004""","#websitedevelopment #smallbusinesssupport #startupindia #entrepreneurindia"),
P("w1-07","Thu 24 Dec, 8:00 AM IST","Showcase",[dict(t="showcase",tag="Eyewear",title="Try it on,",accent="online.",body="Shoppers filter frames by style and price, try them on virtually and order complete glasses from their phone.",site="MyNewFrames",shot="frames")],
"""What if your customers could try your products before they visit? \U0001F453

MyNewFrames is an online eyewear store we built, with virtual try-on, collections for women, men and kids, lens options and complete glasses under \u20B91,000.

Features like this aren't just for big brands. We build online stores for small businesses too, with payments, orders and stock management included.

Curious what's possible for your shop? WhatsApp +91 94672 80004""","#eyewear #opticalstore #ecommerceindia #onlinestore #virtualtryon"),
P("w1-08","Thu 24 Dec, 7:00 PM IST","Tips carousel",[
 dict(t="cover",tag="Checklist",title="6 things every",accent="small business website needs.",body="Save this before you build (or rebuild) your site."),
 dict(t="point",page="1 / 6",n="1",title="A clear headline.",body="In 3 seconds a visitor should know what you sell and where.",fix="\u201cBridal jewellery in Karol Bagh\u201d beats \u201cWelcome to our website\u201d."),
 dict(t="point",page="2 / 6",n="2",title="One-tap WhatsApp.",body="Indian customers prefer chatting to filling forms.",fix="a WhatsApp button that pre-fills the product or service they're looking at."),
 dict(t="point",page="3 / 6",n="3",title="Real photos.",body="Your products, your shop, your team. Stock photos don't build trust.",fix="we use your Instagram photos and make them look their best."),
 dict(t="point",page="4 / 6",n="4",title="Prices, or a range.",body="Hidden prices make people leave instead of asking.",fix="show prices or a \u201cfrom \u20B9\u201d range on every product or service."),
 dict(t="point",page="5 / 6",n="5",title="Mobile first.",body="Most of your visitors are on a phone.",fix="design for the phone screen first, then the desktop."),
 dict(t="point",page="6 / 6",n="6",title="Google Maps and hours.",body="Local customers want to know if you're open and how to get there.",fix="add your map, address and opening hours to every page.",next="Last one →"),
 dict(t="end",title="Want all six?",accent="Done for you.",body="Every WebsiteMadeRight site includes all of these as standard, from \u20B97,999 for the first year.")],
"""Building a website? Don't skip these 6 basics. \U0001F4CB

We see it all the time: beautiful sites that never get enquiries because the WhatsApp button is hidden, prices are missing, or it's slow on a phone.

Swipe through, save it, and check your own site. No website yet? We include all six as standard.

\U0001F4F2 WhatsApp +91 94672 80004 for a free preview""","#websitetips #webdesigntips #smallbusinesstips #businessgrowth"),
P("w1-09","Fri 25 Dec, 8:00 AM IST","Pricing",[dict(t="price",tag="Clear prices",title="Pick what your",accent="business needs.",body="Hosting, SSL and support are included for the first year.",plans=[("Business Website","Get found and receive enquiries","\u20B97,999"),("Product Catalogue","Show products, get WhatsApp enquiries","\u20B914,999"),("Online Store","Take orders and payments online","\u20B929,999")],note="Domain and paid third-party services are separate. GST and the full quote are confirmed before you commit.")],
"""No hidden fees. No surprise invoices. Just clear prices. \U0001F4B0

\U0001F7E2 Business Website, from \u20B97,999 for the first year: get found on Google and receive enquiries
\U0001F7E2 Product Catalogue, from \u20B914,999: show your products and get WhatsApp enquiries
\U0001F7E2 Online Store, from \u20B929,999: accept orders and payments online

Every plan includes personalised design, mobile-friendly layouts, SEO basics, WhatsApp enquiries, hosting and support for the first year. And you own your website.

Not sure which fits? Tell us what you sell and we'll recommend one.""","#websitepricing #affordablewebsite #businesswebsite #msme"),
P("w1-10","Fri 25 Dec, 7:00 PM IST","Showcase",[dict(t="showcase",tag="Sweet shop",title="Fresh mithai,",accent="ordered online.",body="Customers pick sweets by weight, choose a delivery time and pay by UPI. You just pack the box.",site="Mithai & More, Karnal",shot="mithai")],
"""Festive season means a phone that never stops ringing. \U0001F36C

Mithai & More is a sample sweet shop and chaat website we built. Customers browse the menu, choose pack sizes like 500 g or 1 kg, schedule delivery and pay by UPI, card or cash. Gift boxes and hampers get their own page.

Run a sweet shop, bakery, caf\u00e9 or restaurant? Let your customers order without calling.

\U0001F4F2 WhatsApp +91 94672 80004 for a free preview""","#sweetshop #mithai #foodbusiness #restaurantwebsite #cloudkitchen"),
P("w1-11","Sat 26 Dec, 8:00 AM IST","Myth buster",[dict(t="big",tag="Myth vs fact",kicker="\u201cA website is too expensive for my shop\u201d",title="About \u20B922",accent="a day.",body="Our Business Website starts at \u20B97,999 for the first year, with hosting and support included. That's less than a cup of chai a day for a shop that's open 24/7.")],
"""\u201cWebsites are only for big companies.\u201d Not anymore. \u2615

\u20B97,999 a year works out to about \u20B922 a day. For that you get a professionally designed website, hosting, SSL security, Google Maps, WhatsApp enquiries and technical support.

One extra customer a month usually covers it.

Want to see what yours would look like first? The preview is free.
\U0001F4F2 WhatsApp +91 94672 80004""","#smallbusinessindia #localshop #shoplocal #vocalforlocal"),
P("w1-12","Sat 26 Dec, 7:00 PM IST","Showcase",[dict(t="showcase",tag="Salon",title="Bookings,",accent="even after hours.",body="Clients see treatments, prices and free slots with their favourite stylist, and book in under a minute.",site="Salon Appointments, Mumbai",shot="salon")],
"""How many bookings do you miss when the salon is closed? \U0001F487\u200D\u2640\uFE0F

Salon Appointments is a sample salon website we built. Clients see every service with prices, pick a stylist, choose a free slot and book. They pay at the salon after their visit. It also shows before-and-after results and current offers.

Perfect for salons, spas, clinics and studios.

\U0001F4F2 WhatsApp +91 94672 80004 for a free preview of yours""","#salonowner #beautysalon #salonbusiness #appointmentbooking #clinicwebsite"),
P("w1-13","Sun 27 Dec, 8:00 AM IST","Trust",[dict(t="list",tag="Our promise",title="Feel confident",accent="before you commit.",items=["Free personalised preview, no obligation","Pay 50% to start, balance only after you approve","You own your website and domain","Two rounds of revisions before launch","Real people you can call or video chat"],cta="Talk to us on WhatsApp")],
"""Choosing who builds your website is a big decision. Here's how we make it easy. \U0001F91D

No pressure, no surprises. You see your design before paying anything, you pay the balance only after you approve the finished site, and the website and domain are yours.

Want to know who's building your site? We're happy to talk on the phone or a video call first.

\U0001F4F2 +91 94672 80004""","#trustedbusiness #websitedesigner #webdesignindia #customerfirst"),
P("w1-14","Sun 27 Dec, 7:00 PM IST","Portfolio",[
 dict(t="grid",tag="Our work",title="One studio,",accent="every kind of business.",sites=[("aurelle","Jewellery"),("drape","Boutique"),("frames","Eyewear")]),
 dict(t="grid",tag="Our work",title="Food, beauty",accent="and more.",sites=[("mithai","Sweet shop"),("salon","Salon"),("wmr","Your business?")],footr="websitemaderight.com"),
 dict(t="end",title="Your business",accent="could be next.",body="Jewellers, boutiques, salons, restaurants, clinics and growing businesses. Tell us what you sell and see your free preview.")],
"""Jewellery, fashion, eyewear, food, beauty. \u2728 Swipe to see some of the websites we've built.

Each one is designed around how that business actually sells, whether that's WhatsApp enquiries, online orders, virtual try-on or appointment booking.

Which one is closest to your business? Tell us in the comments, or send us your Instagram handle for a free preview.

\U0001F4F2 WhatsApp +91 94672 80004""","#portfolio #webdesigner #websitedesigner #webdesignindia"),
]
json.dump(posts, open("/home/user/ig/week1.json","w"), indent=1, ensure_ascii=False)
print(len(posts), sum(len(p['slides']) for p in posts))
