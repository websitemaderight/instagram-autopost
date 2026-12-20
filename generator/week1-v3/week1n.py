import json
# Week 1, made again from scratch with the optimised skill (SKILL-v2, saved 19 Dec 2026).
# Mon 21 - Sun 27 Dec 2026. Feed 08:00 + 19:00 IST.
HT_CORE = "#WebsiteMadeRight #smallbusiness #websitedesign #localbusiness"
WA = "https://wa.me/919467280004"
PREVIEW_FB = "Free preview before you pay. Message us on WhatsApp: " + WA


def P(id, d, h, pillar, keyword, slides, caption, caption_fb, tags, note):
    t = "\n\n" + tags + " " + HT_CORE
    return dict(id=id, publish_at=f"2026-12-{d:02d}T{h:02d}:00:00+05:30", pillar=pillar, keyword=keyword,
                slides=slides, caption=caption.strip() + t, caption_fb=caption_fb.strip() + t, note=note)


S = 1
posts = [
# ---------------- Mon 21 ----------------
P("w1-01", 21, 8, "Educational (non-selling)", "PREVIEW",
[dict(t="listing", biz="Your Business", cat="Boutique", when="Same day. Same time. 11 AM.", title="Google says open.", accent="Your shutter says closed.", swipe="Swipe for the 2-minute fix →", sig=S),
 dict(t="howto", tag="Save this", title="The 2-minute", accent="fix.",
  steps=["Search <b>my business</b> on Google", "Tap <b>Edit profile</b>, then <b>Business information</b>, then <b>Hours</b>", "Next to <b>Special hours</b>, tap Edit and add the date", "Keep <b>Closed</b> ticked, or set that day's hours. Save."],
  note="For 1 January, a family wedding, a festival or a day off.",
  source="Source: Google Business Profile Help, \"Set special hours\"", swipe="Swipe →", sig=S),
 dict(t="showcase", tag="Template site", title="Your website", accent="says it too.",
  body="Our food store template shows when it's closed and when it opens next.", site="Local food store", shot="food-closed",
  callout="“We're closed now. Your order will be prepared after we open tomorrow at 8:00 am.”", cy=800, ry=224, rh=100, hook="Comment PREVIEW", sig=S)],
"""Customer comes all the way to your shop. Shutter down. Google said "Open now". 😬

Closing for 1 January, a family wedding or a festival? Set Special hours on your Google Business Profile for that date. It takes two minutes, and the steps are on slide 2. Save this for the next time you close.

Your website should say it too. Our food store template shows customers when it's closed and when it opens next.

Want a website that does this for your business? Comment PREVIEW.""",
"""Customer comes all the way to your shop. Shutter down. Google said "Open now". 😬

Closing for 1 January, a family wedding or a festival? Set Special hours on your Google Business Profile for that date. It takes two minutes, and the steps are on slide 2. Save this for the next time you close.

Google's guide: https://support.google.com/business/answer/6303076

Your website should say it too. Our food store template shows customers when it's closed and when it opens next: https://localfoodstore.websitemaderight.com
""" + PREVIEW_FB,
"#googlebusinessprofile #smallbusinesstips #localbusiness",
dict(audience="Any local business owner who closes for a day", message="If you close for a day, tell Google (and your website), or customers turn up to a closed shutter.",
  words="Google says open. Your shutter says closed. (7)", link="Slide 3: our food store template shows closed status and next opening", feature="Food store closed banner with next opening time (checked 20 Dec)", dm="PREVIEW: how to get a free preview",
  why="Opens on a painful moment, gives saveable steps, ends on a website feature that solves the same problem.", source="https://support.google.com/business/answer/6303076",
  concerns="The listing card on slide 1 is a drawing, not a Google screenshot, and carries no Google logo.")),

P("w1-02", 21, 19, "Funny (non-selling)", "PREVIEW",
[dict(t="shutter", kicker="9:58 PM. शटर आधा नीचे।", title="“बस 2 minute,<br>देखना है।”",
  punch="11:15 PM:<br>“Online भी मिलता है क्या?”", hook="Comment PREVIEW", sig=S)],
"""शटर आधा नीचे, lights आधी off, और फिर भी… 😅

Every business owner has met this customer. Most of us have been this customer somewhere too.

If your collection could stay open online after the shutter comes down, comment PREVIEW and we'll show you what your website could look like.""",
"""शटर आधा नीचे, lights आधी off, और फिर भी… 😅

Every business owner has met this customer. Most of us have been this customer somewhere too.

Want your collection to stay open online after the shutter comes down? See your website before you pay anything: """ + WA,
"#businessowner #smallbusinesslife #retaillife",
dict(audience="Owners of walk-in businesses (boutiques, gift, general stores)", message="The late customer who keeps you open an hour then asks if it's online.",
  words="Title 5, punchline 6", link="Punchline itself is about buying online; signature does the brand work", feature="None", dm="PREVIEW",
  why="Serious setup to absurd reversal, a moment every owner has lived; the last line lands the website link without a pitch.",
  experiment="Hindi (Devanagari) punchline", concerns="")),

# ---------------- Tue 22 ----------------
P("w1-03", 22, 8, "Website demo (selling)", "SALON",
[dict(t="showcase", tag="Template site", title="Next free slot?", accent="On the homepage.",
  body="Customers see it the moment they open your salon's website.", site="Salon Appointments", shot="salon-home", swipe="Swipe to book it →", sig=S),
 dict(t="showcase", tag="Template site", title="Pick a stylist.", accent="Booked.",
  body="Date, time and stylist in under a minute. They pay at the salon after the visit.", site="Salon Appointments", shot="salon-book", hook="Comment SALON", sig=S)],
"""“कल 4 बजे free हो?” is one message you can stop answering.

On our salon template website, the next free slot sits right on the homepage. Customers pick the date, time and stylist and book in under a minute. They pay at the salon after the visit, so nothing changes at your counter.

Comment SALON and we'll DM you the link, so you can try booking it yourself.""",
"""“कल 4 बजे free हो?” is one message you can stop answering.

On our salon template website, the next free slot sits right on the homepage. Customers pick the date, time and stylist and book in under a minute. They pay at the salon after the visit, so nothing changes at your counter.

Try booking it yourself: https://salonbookings.websitemaderight.com
""" + PREVIEW_FB,
"#salonbusiness #salonowner #beautysalon #parlour",
dict(audience="Salon and parlour owners", message="Customers see your next free slot and book it themselves.",
  words="Next free slot? (3) / Pick a stylist. Booked. (4)", link="Shown on our salon template site", feature="Next free slot on homepage; date, time and stylist booking; pay at salon (checked 19 Dec)",
  dm="SALON: salon template link", why="Shows a real interaction in two swipes; solves the 'are you free?' messages.", concerns="")),

P("w1-04", 22, 19, "Funny (non-selling)", "BOUTIQUE",
[dict(t="notes", date="Tuesday 22 December", title="Kept aside 🙏", tsize=96, isize=56, bsize=74, bgap=110,
  items=["Red lehenga: “Sunday पक्का”", "Blue suit: “husband से पूछ के”", "Sharara set: “salary आने दो”", "Pink anarkali: “मम्मी को दिखाना है”"],
  body="<b style='color:#10231F'>Still for sale:<br>the mannequin.</b>", hook="Comment BOUTIQUE", sig=S)],
"""Every boutique has this list. Some keep it on paper behind the counter. 😅

The mannequin is the only one who has never asked for anything to be kept aside.

Running a boutique? Comment BOUTIQUE and we'll DM you our boutique template website, where customers browse the collection and add to bag on their own.""",
"""Every boutique has this list. Some keep it on paper behind the counter. 😅

The mannequin is the only one who has never asked for anything to be kept aside.

Running a boutique? Here's our boutique template website, where customers browse the collection and add to bag on their own: https://clothingstore.websitemaderight.com""",
"#boutique #boutiqueowner #boutiquelife #ethnicwear",
dict(audience="Boutique owners", message="Everything in the shop is 'kept aside', except the mannequin.",
  words="Kept aside (2), punchline 6", link="Signature; caption mentions boutique template", feature="Add to bag on The Drape Room (caption only)", dm="BOUTIQUE: boutique template link",
  why="Repeated behaviour to an unexpected final line; the reasons are gentle and recognisable, the joke is on the situation.",
  experiment="English punchline", concerns="")),

# ---------------- Wed 23 ----------------
P("w1-05", 23, 8, "Educational (non-selling)", "PREVIEW",
[dict(t="cover", tag="Save this", title="One product.", accent="Five photos.", size=160, body="The five that answer customers' questions before they message you.", footl="Swipe →", sig=S),
 dict(t="tip", page="1 / 5", n="1", title="The front, in daylight.", body="Near a window, no flash. True colour means fewer “असली colour कैसा है?” messages.", swipe="Swipe →", sig=S),
 dict(t="tip", page="2 / 5", n="2", title="The close-up.", body="Embroidery, stones, stitching, texture. The detail is what they're paying for.", swipe="Swipe →", sig=S),
 dict(t="tip", page="3 / 5", n="3", title="Worn or in use.", body="On a hand, a person or a table, so they can picture it in their life.", swipe="Swipe →", sig=S),
 dict(t="tip", page="4 / 5", n="4", title="Something for size.", body="A hand, a coin or a ruler beside it. Fewer “कितना बड़ा है?” questions.", swipe="Swipe →", sig=S),
 dict(t="tip", page="5 / 5", n="5", title="The back or inside.", body="They'll ask about it anyway. Show it once.", bg="#E7F1E9", hook="Comment PREVIEW", sig=S)],
"""Most product questions in your DMs are really photo questions. "Back side?" "Asli colour?" "Size?"

Save this for your next photo session. Five photos per product answers the usual ones.

On a website, every product gets its own page with all its photos together, so the answers are there before anyone asks. Comment PREVIEW to see how yours would look.""",
"""Most product questions in your DMs are really photo questions. "Back side?" "Asli colour?" "Size?"

Save this for your next photo session. Five photos per product answers the usual ones.

On a website, every product gets its own page with all its photos together, so the answers are there before anyone asks. """ + PREVIEW_FB,
"#productphotography #smallbusinesstips #boutiquebusiness #jewellerybusiness",
dict(audience="Owners who sell products (boutiques, jewellers, gifts)", message="Five photos per product answer most customer questions.",
  words="One product. Five photos. (4)", link="Product pages on a website keep all photos together", feature="None (tip)", dm="PREVIEW",
  why="Practical, saveable checklist; each slide has one point and a reason to swipe.", concerns="")),

P("w1-06", 23, 19, "Promotional (selling)", "PRICE",
[dict(t="list", tag="Business Website", title="Starting from ₹7,999.", accent="What's in it?",
  items=["Design made for your business", "Hosting and SSL (the padlock)", "Basic SEO, so Google can read it", "Support after launch", "A free preview before you pay", "The website is yours"],
  note="50% to start, the rest after you approve. Domain and GST confirmed separately.", hook="Comment PRICE", sig=S)],
"""“Website बनवाने में कितना लगेगा?” Here's the straight answer.

Our Business Website plan starts from ₹7,999 and includes design, hosting, SSL, basic SEO and support. You see a free preview before paying anything, pay 50% to start and the rest after you approve, and the website belongs to you. Domain and GST are confirmed separately.

Comment PRICE and we'll DM you all three plans.""",
"""“Website बनवाने में कितना लगेगा?” Here's the straight answer.

Our Business Website plan starts from ₹7,999 and includes design, hosting, SSL, basic SEO and support. You see a free preview before paying anything, pay 50% to start and the rest after you approve, and the website belongs to you. Domain and GST are confirmed separately.

All plans: https://websitemaderight.com
""" + PREVIEW_FB,
"#websitedesign #websiteforbusiness #businesswebsite",
dict(audience="Owners pricing a website", message="₹7,999 gets a full Business Website: design, hosting, SSL, basic SEO, support, free preview.",
  words="Starting from ₹7,999. What's in it? (6)", link="Direct offer", feature="Brand facts only", dm="PRICE: the three plans",
  why="Answers the first question every owner has, with the trust details (preview, 50%, ownership).", concerns="")),

# ---------------- Thu 24 ----------------
P("w1-07", 24, 8, "Funny (non-selling)", "SWEETS",
[dict(t="receipt", kicker="Bua जी आई थीं। 🎁", shop="MITHAI GHAR", sub="Bill no. 0047 · 24/12",
  rows=[["Kaju katli 1 kg", "₹1,100"], ["Gift box x2", "₹1,400"], ["Pinni 500 g", "₹450"], ["Discount", "मम्मी ने दिया"]],
  total="₹2,950", line=["Payment mode", "—"], stamp="PAID: आशीर्वाद", bg="#FFC9B5", hook="Comment SWEETS", sig=S)],
"""Festive season का हिसाब: sales बढ़ीं, payment… आशीर्वाद में आया। 😄

Every family business has a Bua, a Mama or a neighbour aunty on this bill.

Running a mithai or food business? Comment SWEETS and we'll DM you our mithai and food template website, where customers browse the menu and order on their own.""",
"""Festive season का हिसाब: sales बढ़ीं, payment… आशीर्वाद में आया। 😄

Every family business has a Bua, a Mama or a neighbour aunty on this bill.

Running a mithai or food business? Here's our mithai and food template website, where customers browse the menu and order on their own: https://localfoodstore.websitemaderight.com""",
"#mithai #sweetshop #familybusiness #festiveseason",
dict(audience="Sweet shop and family business owners", message="Family customers pay in blessings.",
  words="Kicker 4, stamp 2", link="Signature; caption mentions food template", feature="Menu and ordering on the food template (caption only, checked 19 Dec)", dm="SWEETS: food template link",
  why="A visual punchline (the stamp) on a familiar object; warm, festive, very shareable with family.", experiment="Hindi (Devanagari) punchline",
  concerns="Fictional bill, no real shop name.")),

P("w1-08", 24, 19, "Website demo (selling)", "CATALOGUE",
[dict(t="showcase", tag="Template site", title="Which Creta?", accent="2020 or 2024?",
  body="Customers type their car and pick the exact model.", site="SKI Automotive Accessories", shot="ski-type", swipe="Swipe →", sig=S),
 dict(t="showcase", tag="Template site", title="Then browse", accent="for that car.",
  body="The whole range, with their car already selected.", site="SKI Automotive Accessories", shot="ski-creta", hook="Comment CATALOGUE", sig=S)],
"""“भाई, ये मेरी गाड़ी में आएगा?” The most asked question in car accessories.

On our product catalogue template, SKI Automotive Accessories, customers start with their car: type the model, pick the exact generation, and browse the range with that car selected. When they're ready, Chat on WhatsApp is one tap away.

Comment CATALOGUE and we'll DM you the link to try it.""",
"""“भाई, ये मेरी गाड़ी में आएगा?” The most asked question in car accessories.

On our product catalogue template, SKI Automotive Accessories, customers start with their car: type the model, pick the exact generation, and browse the range with that car selected. When they're ready, Chat on WhatsApp is one tap away.

Try it: https://automotivestore.websitemaderight.com
""" + PREVIEW_FB,
"#caraccessories #automotivebusiness #productcatalogue",
dict(audience="Owners with many product variants (auto accessories, spares, any big catalogue)", message="Customers find products by their car model.",
  words="Which Creta? 2020 or 2024? (5)", link="Shown on our catalogue template", feature="Car model search with generations, vehicle-selected catalogue, Chat on WhatsApp (checked 19 Dec)",
  dm="CATALOGUE: catalogue template link", why="Opens on the exact question customers ask; shows a feature most catalogues don't have.", concerns="")),

# ---------------- Fri 25 ----------------
P("w1-09", 25, 8, "Interactive (non-selling)", "PREVIEW",
[dict(t="bold", bg="#9FEBD0", kicker="Fill in the blank", title="“भैया, थोड़ा<br><span style='display:inline-block;width:330px;border-bottom:12px solid #10231F;height:90px;vertical-align:baseline'></span> करो।”", size=120,
  body="Business owners, you already know the answer. 😄", emoji="✍️", hook="Comment PREVIEW", sig=S)],
"""Merry Christmas! Quick one for every business owner. 🎄

Fill in the blank in the comments. We'll guess the most popular answer already, but surprise us.

And if you'd like a free preview of your own website, comment PREVIEW.""",
"""Merry Christmas! Quick one for every business owner. 🎄

Fill in the blank in the comments. We'll guess the most popular answer already, but surprise us.

Want a free preview of your own website? """ + WA,
"#businessowner #smallbusinesslife #shopkeeper",
dict(audience="All owners", message="The line every owner hears: thoda ___ karo.", words="5", link="Signature", feature="None", dm="PREVIEW",
  why="Zero-effort comment prompt with an answer everyone knows; good for comments on a slow holiday morning.", concerns="")),

P("w1-10", 25, 19, "Funny (non-selling)", "JEWELLERY",
[dict(t="roll", kicker="Recents · 47 photos", title="Necklace photoshoot.<br>47 photos.", img="img/pendant.jpg", count=20,
  punch="Posted: the first one.", hook="Comment JEWELLERY", sig=S)],
"""Window light, velvet cloth, phone on a stack of boxes, 47 tries… and photo number 1 wins. Every time. 📸

Jewellers, how many did you take for your last post?

Comment JEWELLERY and we'll DM you our jewellery template website, where every piece gets its own page and an "Enquire about this piece" button.""",
"""Window light, velvet cloth, phone on a stack of boxes, 47 tries… and photo number 1 wins. Every time. 📸

Jewellers, how many did you take for your last post?

Here's our jewellery template website, where every piece gets its own page and an "Enquire about this piece" button: https://jewellerystore.websitemaderight.com""",
"#jewellerybusiness #jewelleryphotography #jeweller #goldjewellery",
dict(audience="Jewellers and anyone who shoots their own products", message="47 photos, and the first one gets posted.",
  words="Title 4, punchline 4", link="Signature; caption mentions jewellery template", feature="Enquire about this piece on Aurelle (caption only, checked 19 Dec)", dm="JEWELLERY: jewellery template link",
  why="Expectation vs reality on a camera roll everyone recognises; the punchline is short and visual.", experiment="English punchline",
  concerns="Photo is the free Unsplash image our Aurelle template already uses.")),

# ---------------- Sat 26 ----------------
P("w1-11", 26, 8, "Website demo (selling)", "CLOTHING",
[dict(t="showcase", tag="Template site", title="XS to XXL.", accent="Or made to measure.",
  body="Customers pick a ready size or Made to measure, right on the product page.", site="The Drape Room", shot="drape-measure", hook="Comment CLOTHING", sig=S)],
"""“Size chart भेजो… मेरा size M और L के बीच में है।”

On our boutique template website, The Drape Room, every product page has ready sizes and a Made to measure option, with the timing written right there: ready sizes leave in 2 days, made to measure takes 10 to 14 days. Customers add it to the bag and check out on their own.

Comment CLOTHING and we'll DM you the link.""",
"""“Size chart भेजो… मेरा size M और L के बीच में है।”

On our boutique template website, The Drape Room, every product page has ready sizes and a Made to measure option, with the timing written right there: ready sizes leave in 2 days, made to measure takes 10 to 14 days. Customers add it to the bag and check out on their own.

See it: https://clothingstore.websitemaderight.com
""" + PREVIEW_FB,
"#boutique #boutiquebusiness #madetomeasure #ethnicwear",
dict(audience="Boutiques that stitch to measure", message="Ready sizes and made-to-measure, chosen on the product page.",
  words="XS to XXL. Or made to measure. (7)", link="Shown on our boutique template", feature="Size picker with Made to measure (+₹400), delivery times, add to bag (checked 19 Dec)",
  dm="CLOTHING: boutique template link", why="Most boutique sites stop at sizes; tailoring is what these owners actually sell.", concerns="")),

P("w1-12", 26, 19, "Educational (non-selling)", "PREVIEW",
[dict(t="cover", tag="Worth knowing", title="Basic SEO,", accent="in plain words.", size=150, body="What it actually means for a small business website.", footl="Swipe →", sig=S),
 dict(t="tip", page="1 / 5", n="1", title="A clear title on every page.", body="Like “Bridal lehengas in Jaipur”, not “Home”. It's what Google shows.", swipe="Swipe →", sig=S),
 dict(t="tip", page="2 / 5", n="2", title="Words customers search.", body="“Mithai shop in Karnal”, not “Welcome to our world of sweetness”.", swipe="Swipe →", sig=S),
 dict(t="tip", page="3 / 5", n="3", title="Real text, not photos of text.", body="Google reads typed text far better than a price list photo.", swipe="Swipe →", sig=S),
 dict(t="tip", page="4 / 5", n="4", title="Quick on a phone.", body="Your customers open it on a phone, often on mobile data.", swipe="Swipe →", sig=S),
 dict(t="tip", page="5 / 5", n="5", title="Same details everywhere.", body="Same name, address and phone on your website and your Google profile.", bg="#E7F1E9", hook="Comment PREVIEW", sig=S)],
"""Nobody can honestly promise you rank number 1 on Google. Anyone who does, ask them how. 🙂

What basic SEO does is simpler: it makes your website easy for Google to read and easy for customers to find by the words they actually type. These five cover the basics. Save this and check them on your own website.

Questions about yours? Comment PREVIEW.""",
"""Nobody can honestly promise you rank number 1 on Google. Anyone who does, ask them how. 🙂

What basic SEO does is simpler: it makes your website easy for Google to read and easy for customers to find by the words they actually type. These five cover the basics. Save this and check them on your own website.

""" + PREVIEW_FB,
"#seo #localseo #smallbusinesstips #googlesearch",
dict(audience="Owners who've heard 'SEO' and don't know what it means", message="Basic SEO is five plain things that help Google read your website.",
  words="Basic SEO, in plain words. (5)", link="Educational; no pitch", feature="None (tip)", dm="PREVIEW",
  why="Demystifies a word every agency throws around; honest about rankings, which builds trust.", concerns="")),

# ---------------- Sun 27 ----------------
P("w1-13", 27, 8, "Interactive (non-selling)", "PREVIEW",
[dict(t="poll", kicker="Business owners, be honest", title="Which is harder?",
  opts=["Getting the real colour in a photo", "Pricing something brand new", "Taking a whole Sunday off", "Remembering who asked for what"],
  hook="Comment PREVIEW", sig=S)],
"""Sunday question. Comment A, B, C or D. 👇

We think C wins, but we've been wrong before.

If you'd like a free preview of your own website, comment PREVIEW.""",
"""Sunday question. Comment A, B, C or D. 👇

We think C wins, but we've been wrong before.

Want a free preview of your own website? """ + WA,
"#businessowner #smallbusinesslife #entrepreneurindia",
dict(audience="All owners", message="Pick the hardest everyday part of running a business.", words="Which is harder? (3)", link="Signature", feature="None",
  dm="PREVIEW", why="Easy one-letter answer, every option relatable; Sunday morning is a good time for light comments.", concerns="")),

P("w1-14", 27, 19, "Promotional (selling)", "PRICE",
[dict(t="price", tag="Plans", title="Which plan", accent="fits you?", body="Pick by what your customers need to do.",
  plans=[["Business Website", "Find you, call, WhatsApp, visit", "₹7,999"], ["Product Catalogue", "Browse your full range, enquire", "₹14,999"], ["Online Store", "Add to cart and check out", "₹29,999"]],
  note="Design, hosting, SSL, basic SEO and support in every plan. Free preview before you pay. Domain and GST confirmed separately.", hook="Comment PRICE", sig=S)],
"""Not sure which website you need? Start with what your customers should be able to do.

Just find you, call and visit: Business Website, starting from ₹7,999.
Browse your whole range and enquire: Product Catalogue, ₹14,999.
Add to cart and check out: Online Store, ₹29,999.

Every plan includes design, hosting, SSL, basic SEO and support, and you see a free preview before you pay. Comment PRICE and we'll DM you the details.""",
"""Not sure which website you need? Start with what your customers should be able to do.

Just find you, call and visit: Business Website, starting from ₹7,999.
Browse your whole range and enquire: Product Catalogue, ₹14,999.
Add to cart and check out: Online Store, ₹29,999.

Every plan includes design, hosting, SSL, basic SEO and support, and you see a free preview before you pay. Details: https://websitemaderight.com
""" + PREVIEW_FB,
"#websitedesign #websiteforbusiness #onlinestore",
dict(audience="Owners ready to choose", message="Choose your plan by what your customers need to do.", words="Which plan fits you? (4)", link="Direct offer",
  feature="Brand facts only", dm="PRICE: the three plans", why="Plan comparison by need, not by features, which is how owners think.", concerns="")),
]

if __name__ == "__main__":
    json.dump(posts, open("week1n.json", "w"), indent=1, ensure_ascii=False)
    print(len(posts), "posts")
