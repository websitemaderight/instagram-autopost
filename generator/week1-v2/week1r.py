import json
# Week 1 remake (Mon 21 - Sun 27 Dec 2026) under the updated skill:
# creative mission, headline limits, humour rules, brand signature, visual hierarchy.
HT_CORE = "#WebsiteMadeRight #smallbusiness #websitedesign #localbusiness"
WA = "https://wa.me/919467280004"
def P(id, publish_at, pillar, keyword, slides, caption, caption_fb, tags, inspiration=""):
    t = "\n\n" + tags + " " + HT_CORE
    return dict(id=id, publish_at=publish_at, pillar=pillar, keyword=keyword, slides=slides,
                caption=caption.strip() + t, caption_fb=caption_fb.strip() + t, inspiration=inspiration)
D = lambda d, h: f"2026-12-{d:02d}T{h:02d}:00:00+05:30"
SIG = 1
PREVIEW_FB = "Websites starting from ₹7,999, with a free preview before you pay: " + WA

posts = [
# ---------- Mon 21 ----------
P("w1-01", D(21, 8), "Website demo (selling)", "CLOTHING",
[dict(t="showcase", tag="Template site", title="Browse. Pick.", accent="Check out.",
  body="On our boutique template, customers shop the collection and check out themselves.",
  site="The Drape Room", shot="drape", hook="Comment CLOTHING", sig=SIG)],
"""Your customer at 10 PM: scrolling, picking, adding to bag. You: asleep.

That's our boutique template website, The Drape Room. Customers browse the whole collection, add pieces to their bag and go through checkout on their own. Online payment is being added next.

Comment CLOTHING and we'll DM you the link to try it on your phone.""",
"""Your customer at 10 PM: scrolling, picking, adding to bag. You: asleep.

That's our boutique template website, The Drape Room. Customers browse the whole collection, add pieces to their bag and go through checkout on their own. Online payment is being added next.

Try it on your phone: https://clothingstore.websitemaderight.com
""" + PREVIEW_FB,
"#boutique #boutiquebusiness #clothingbrand"),

P("w1-02", D(21, 19), "Funny (non-selling)", "PREVIEW",
[dict(t="chat", tag="Every single day", title="Shop कहाँ है?", accent="",
  msgs=[["in", "Bhaiya shop कहाँ है?"], ["out", "Main market, bank के सामने"], ["in", "कौन सा bank?"],
        ["out", "📍 Location"], ["in", "पहुँच गया। आप कहाँ हो?"]],
  body="Your address, on your own website. Once.", hook="Comment PREVIEW", sig=SIG)],
"""Location भेज दी, landmark बता दिया, फिर भी... 😅

Every business owner has had this exact chat. A website keeps your address, landmark and phone number in one place, ready to share.

Comment PREVIEW and we'll show you what yours could look like.""",
"""Location भेज दी, landmark बता दिया, फिर भी... 😅

Every business owner has had this exact chat. A website keeps your address, landmark and phone number in one place, ready to share.

""" + PREVIEW_FB,
"#businessowner #smallbusinesslife"),

# ---------- Tue 22 ----------
P("w1-03", D(22, 8), "Educational (non-selling)", "PREVIEW",
[dict(t="list", tag="Save this", title="Your contact page", accent="needs these 5.",
  items=["A phone number you actually answer", "A WhatsApp chat button", "Full address with a landmark",
         "Opening hours, kept up to date", "A map pin that opens directions"],
  hook="Comment PREVIEW", sig=SIG)],
"""Most customers who visit a business website check one page first: how to reach you.

Save this checklist and look at your own contact page, Google profile or Instagram bio tonight. Missing one? That's a customer who gave up.

Want us to look at yours, or build one that has all five? Comment PREVIEW.""",
"""Most customers who visit a business website check one page first: how to reach you.

Save this checklist and look at your own contact page, Google profile or Instagram bio tonight.

Want one that has all five? """ + PREVIEW_FB,
"#smallbusinesstips #businesstips"),

P("w1-04", D(22, 19), "Relatable (non-selling)", "PREVIEW",
[dict(t="notes", date="Tuesday", title="Today's plan",
  items=["Shoot new stock photos", "Update the price list", "Post on Instagram", "Finally do the accounts"],
  body="What actually happened: answered \"price?\" 43 times. 🫠", hook="Comment PREVIEW", sig=SIG)],
"""The plan was good. The plan always is. 😅

कल पक्का। Until then, a website can answer the usual "price?" and "कहाँ है?" questions while you do the actual work.

Comment PREVIEW if today went exactly like this.""",
"""The plan was good. The plan always is. 😅

कल पक्का। Until then, a website can answer the usual "price?" and "कहाँ है?" questions while you do the actual work.

""" + PREVIEW_FB,
"#businessowner #entrepreneurlife"),

# ---------- Wed 23 ----------
P("w1-05", D(23, 8), "Interactive (non-selling)", "PREVIEW",
[dict(t="bold", bg="#9FEBD0", kicker="Quick test", title="Google your business name. What shows up?",
  size=88, body="Tell us honestly in the comments.", emoji="🔍", hook="Comment what you found", sig=SIG)],
"""Do it right now, we'll wait. 🔍

Your Instagram? An old Google listing? Someone else's business? Nothing at all?

Comment what you found. If you'd like your own website to be the answer, comment PREVIEW and we'll make you a free preview.""",
"""Do it right now, we'll wait. 🔍

Your Instagram? An old Google listing? Someone else's business? Nothing at all?

Tell us in the comments. Want your own website to show up? """ + PREVIEW_FB,
"#googlesearch #smallbusinesstips"),

P("w1-06", D(23, 19), "Promotional (selling)", "PRICE",
[dict(t="price", tag="Plans", title="Your own website.", accent="Clear prices.",
  body="Design, hosting, SSL, basic SEO and support included.",
  plans=[["Business Website", "Your business, services and contact", "₹7,999"],
         ["Product Catalogue", "Show your full range online", "₹14,999"],
         ["Online Store", "Cart and checkout", "₹29,999"]],
  note="Free preview before you pay. You own the website. Domain and GST confirmed separately.", hook="Comment PRICE", sig=SIG)],
"""No "it depends", no hidden list. Here's what a website with us costs.

Every plan includes design, hosting, SSL, basic SEO and support. You see a free preview before you pay anything, you pay 50% to start and the rest after you approve, and the website is yours.

Comment PRICE and we'll DM you the full plan details.""",
"""No "it depends", no hidden list. Here's what a website with us costs.

Every plan includes design, hosting, SSL, basic SEO and support. You see a free preview before you pay, 50% to start and the rest after you approve, and the website is yours.

Full details: https://websitemaderight.com
""" + PREVIEW_FB,
"#websitedesign #websiteforbusiness"),

# ---------- Thu 24 ----------
P("w1-07", D(24, 8), "Website demo (selling)", "JEWELLERY",
[dict(t="showcase", tag="Template site", title="No more", accent="\"वो वाला necklace\"",
  body="Customers tap \"Enquire about this piece\". The form already knows which one.",
  site="Aurelle Jewellers", shot="aurelle", hook="Comment JEWELLERY", sig=SIG)],
""""वो वाला, second photo, gold वाला." Not anymore.

On our jewellery template, Aurelle, every piece has an "Enquire about this piece" button. The enquiry form opens with that exact piece filled in. Prices can stay on request, and there's a "Call the showroom" button too.

Comment JEWELLERY and we'll DM you the link.""",
""""वो वाला, second photo, gold वाला." Not anymore.

On our jewellery template, Aurelle, every piece has an "Enquire about this piece" button. The enquiry form opens with that exact piece filled in. Prices can stay on request, and there's a "Call the showroom" button too.

See it: https://jewellerystore.websitemaderight.com
""" + PREVIEW_FB,
"#jewellerybusiness #jewellerystore"),

P("w1-08", D(24, 19), "Funny (non-selling)", "CLOTHING",
[dict(t="chat", tag="Boutique life", title="Blue.", accent="नहीं, दूसरा blue.",
  msgs=[["in", "वो blue kurta है?"], ["out", "📷 📷 📷 📷 📷 📷  6 photos"], ["in", "नहीं, दूसरा वाला blue"],
        ["out", "📷 📷 📷 📷 📷 📷 📷 📷 📷  9 photos"], ["in", "हाँ यही! Green में मिलेगा?"]],
  body="अगली बार? एक link. पूरी collection.", hook="Comment CLOTHING", sig=SIG)],
"""15 photos later... 🥲

Boutique owners, how many shades of blue do you have in your gallery right now?

Comment CLOTHING and we'll DM you our boutique template, where the whole collection sits behind one link.""",
"""15 photos later... 🥲

Boutique owners, how many shades of blue do you have in your gallery right now?

Our boutique template, the whole collection behind one link: https://clothingstore.websitemaderight.com""",
"#boutique #boutiquelife #kurti"),

# ---------- Fri 25 (Christmas) ----------
P("w1-09", D(25, 8), "Relatable (non-selling)", "PREVIEW",
[dict(t="bold", bg="#FF8FB1", kicker="Family trip. 212 photos.", title="180 तो customer screenshots हैं।",
  size=92, body="Your website can answer the usual questions while you're away.", emoji="🏖️",
  hook="Comment PREVIEW", sig=SIG)],
"""Holiday mode: on. Business phone: also on. 🏖️

Merry Christmas to everyone running a business today too. Comment PREVIEW if your gallery looks like this.""",
"""Holiday mode: on. Business phone: also on. 🏖️

Merry Christmas to everyone running a business today too. Tag someone whose gallery looks like this.""",
"#christmas #businessowner #holidays"),

P("w1-10", D(25, 19), "Educational fact (non-selling)", "PREVIEW",
[dict(t="fact", tag="Fact", kicker="Every second, about", big="9,500", title="UPI payments.",
  body="24.72 billion in November 2026 alone. Your customers already shop on their phones.",
  source="Source: NPCI data for November 2026, via Business Today (1 Dec 2026)", hook="Comment PREVIEW", sig=SIG)],
"""That's 24.72 billion UPI payments in a single month, worth ₹31.13 lakh crore.

Your customers are already comfortable finding things and paying on their phones. The question is whether they can find your business there.

Comment PREVIEW if you'd like to see your business on a website of its own.""",
"""That's 24.72 billion UPI payments in a single month, worth ₹31.13 lakh crore (NPCI, November 2026).

Your customers are already comfortable finding things and paying on their phones. Can they find your business there?

""" + PREVIEW_FB,
"#upi #digitalindia #smallbusiness"),

# ---------- Sat 26 ----------
P("w1-11", D(26, 8), "Process (selling)", "PREVIEW",
[dict(t="steps", tag="How it works", title="Preview first.", accent="Pay later.",
  steps=[["Tell us about your business", "A quick WhatsApp chat, nothing formal"],
         ["See your free preview", "Your website, before you pay anything"],
         ["Pay 50% to start", "Only once you like the direction"],
         ["Approve and go live", "Pay the rest. The website is yours."]],
  hook="Comment PREVIEW", sig=SIG)],
"""Buying a website shouldn't feel like a gamble.

With us you see a free preview of your website first. You pay 50% only when you're happy with the direction, and the rest after you approve the final site. And it's yours.

Comment PREVIEW to start with step 1.""",
"""Buying a website shouldn't feel like a gamble.

With us you see a free preview of your website first. You pay 50% only when you're happy with the direction, and the rest after you approve the final site. And it's yours.

Start with step 1: """ + WA,
"#websitedesign #smallbusinessowner"),

P("w1-12", D(26, 19), "Funny (non-selling)", "PRICE",
[dict(t="chat", tag="Every single day", title="Last price?", accent="",
  msgs=[["in", "Last price?"], ["out", "₹1,200"], ["in", "Last last price?"], ["out", "₹1,150"],
        ["in", "Last last last?"], ["out", "अब price नहीं, बस blessings बची हैं 🙏"]],
  body="Same price for everyone, right on your website.", hook="Comment PRICE", sig=SIG)],
"""Negotiation level: expert. 😂

Comment PRICE if you've played this game this week.""",
"""Negotiation level: expert. 😂

Tag a business owner who plays this game every day.""",
"#businessowner #bargaining"),

# ---------- Sun 27 ----------
P("w1-13", D(27, 8), "Educational (non-selling)", "PREVIEW",
[dict(t="big", tag="Worth knowing", kicker="Instagram vs website", title="Instagram is rented.",
  accent="Your website is yours.",
  body="Keep Instagram. Just don't make it the only home your business has.", hook="Comment PREVIEW", sig=SIG)],
"""We love Instagram (obviously, you're here). But the account, the reach and the rules belong to someone else.

Your own website is the one place online that you control: your name, your link, your catalogue, your contact details. Use both.

Comment PREVIEW to see what yours could look like.""",
"""We love Instagram and Facebook. But the account, the reach and the rules belong to someone else.

Your own website is the one place online that you control: your name, your link, your catalogue, your contact details. Use both.

""" + PREVIEW_FB,
"#instagramforbusiness #smallbusinesstips"),

P("w1-14", D(27, 19), "Interactive (non-selling)", "PREVIEW",
[dict(t="bold", bg="#FFD84D", kicker="Sunday. Day off.", title="फ़ोन कितनी बार check किया?",
  size=96, body="Honest number in the comments.", emoji="📱", hook="Comment your number", sig=SIG)],
"""Day off officially. Unofficially... 📱

Comment your honest number. We'll start: a lot.""",
"""Day off officially. Unofficially... 📱

Comment your honest number. We'll start: a lot.""",
"#sundayvibes #businessowner"),
]
json.dump(posts, open("week1r.json", "w"), ensure_ascii=False, indent=1)
print(len(posts))
