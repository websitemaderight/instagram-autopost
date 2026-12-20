import json
HT_CORE = "#websitemaderight #smallbusinessindia #websitedesign #localbusiness #madeinindia"
def P(id, publish_at, pillar, keyword, slides, caption, caption_fb, tags):
    t = "\n\n"+tags+" "+HT_CORE
    return dict(id=id, publish_at=publish_at, pillar=pillar, keyword=keyword, slides=slides, caption=caption.strip()+t, caption_fb=caption_fb.strip()+t)
posts = [
P("w0-01","2026-12-19T08:00:00+05:30","Hello (non-selling)","SALON, CLOTHING, JEWELLERY, FOOD, EYEWEAR, CATALOGUE, PREVIEW",
[dict(t="big",tag="Hello",kicker="Nice to meet you",title="Websites for",accent="small businesses.",body="We're websitemaderight. We design websites for boutiques, jewellers, salons, sweet shops and more. Follow along for tips, a few laughs and the sites we build.",hook="Swipe to see one we built →"),
 dict(t="showcase",tag="Template site",title="Like this,",accent="made for you.",body="One of our template websites. Customers browse by style, pick a size and check out with online payment, all from their phone.",site="The Drape Room, Jaipur",shot="drape",hook="Comment your business type 👇")],
"""Hello, Instagram! 👋

We're websitemaderight, a small studio that builds websites for small businesses: boutiques, jewellers, salons, sweet shops, eyewear stores and more.

This page won't be all sales. Expect quick tips, business-owner humour you'll relate to, and a look at the websites we design. Swipe to see one of them, The Drape Room. 👉

What kind of business do you run? Comment SALON, CLOTHING, JEWELLERY, FOOD or EYEWEAR and we'll DM you a sample website made for that kind of business. Selling to shops or dealers? Comment CATALOGUE for a product catalogue site.

Something else? Comment PREVIEW and we'll tell you how to see a free preview for yours. 👇""",
"""Hello, Facebook! 👋

We're websitemaderight, a small studio that builds websites for small businesses: boutiques, jewellers, salons, sweet shops, eyewear stores and more.

This page won't be all sales. Expect quick tips, business-owner humour you'll relate to, and a look at the websites we design.

Have a look at the sample websites we've built for each kind of business: https://websitemaderight.com

What kind of business do you run? Tell us in the comments. 👇""",
"#smallbusiness #businessowner #indianbusiness #entrepreneurindia"),

P("w0-02","2026-12-19T19:00:00+05:30","Funny (non-selling)","PRICE",
[dict(t="chat",tag="Relatable",title="Every business owner's",accent="DMs, every day.",msgs=[("in","Hi"),("in","Price?"),("in","Price pls"),("in","pp"),("out","It's in the caption 🙂"),("in","Available in red?")],body="Somewhere, a business owner is typing the price for the 100th time today.",hook="Go on, comment PRICE 😄")],
"""क्या आपका WhatsApp chat भी कुछ इस तरह का दिखता है? 😅

"Price?" "Price pls" "pp"… और जब आप बता दो, तो "red में मिलेगा?"

Tag that one friend who runs a business and replies to this all day.

P.S. हाँ, आप भी पूछ सकते हो। बस Comment में PRICE लिखो, और website बनवाने के हमारे prices हम आपको DM में भेज देंगे। 😄""",
"""क्या आपका WhatsApp chat भी कुछ इस तरह का दिखता है? 😅

"Price?" "Price pls" "pp"… और जब आप बता दो, तो "red में मिलेगा?"

Tag that one friend who runs a business and replies to this all day.

P.S. Before you ask us "price?": it's all here 👉 https://websitemaderight.com""",
"#businessownerlife #smallbusinesslife #relatable #businesshumour"),

P("w0-03","2026-12-20T08:00:00+05:30","Showcase","CLOTHING",
[dict(t="showcase",tag="Boutique",title="Pick a size,",accent="check out.",body="Customers browse suits by style, choose a ready size or made to measure, and check out from the bag. No DMs needed.",site="The Drape Room, Jaipur",shot="drape",hook="Comment CLOTHING to try it")],
"""What if your customers could shop your boutique the way they shop on big apps? 🛍️

The Drape Room is one of our template websites. Customers browse by style (anarkali, sharara, palazzo and more), pick a ready size or made to measure, add to bag and check out with online payment.

No "price please?" and no back-and-forth to confirm sizes.

Want to tap around it yourself? Comment CLOTHING and we'll DM you the link to open on your phone. 👇""",
"""What if your customers could shop your boutique the way they shop on big apps? 🛍️

The Drape Room is one of our template websites. Customers browse by style (anarkali, sharara, palazzo and more), pick a ready size or made to measure, add to bag and check out with online payment.

No "price please?" and no back-and-forth to confirm sizes.

Tap around it yourself on your phone 👉 https://clothingstore.websitemaderight.com

Want your boutique like this? We'll design a free homepage preview first. WhatsApp +91 94672 80004""",
"#boutique #boutiqueowner #ethnicwear #boutiquewebsite #onlinestore"),

P("w0-04","2026-12-20T13:00:00+05:30","Engagement (non-selling)","SALON, FOOD, CLOTHING, JEWELLERY, EYEWEAR",
[dict(t="list",tag="Business owner bingo",title="How many have",accent="you heard?",items=["\u201cLast price?\u201d","\u201cIs this available?\u201d on a SOLD post","\u201cSend more pics\u201d, then silence","\u201cI'll come tomorrow\u201d","\u201cWhy is it cheaper online?\u201d"],hook="Comment score + business type")],
"""Business owner bingo! 🎯 How many of these have you heard this week?

1. "Last price?"
2. "Is this available?" on a post that says SOLD
3. "Send more pics"… then silence
4. "I'll come tomorrow"
5. "Why is it cheaper online?"

Comment your score and your business type, like "4 SALON" or "5 FOOD". Every score gets a little something in the DMs for that kind of business. 😄

(We have one each for SALON, FOOD, CLOTHING, JEWELLERY and EYEWEAR.)""",
"""Business owner bingo! 🎯 How many of these have you heard this week?

1. "Last price?"
2. "Is this available?" on a post that says SOLD
3. "Send more pics"… then silence
4. "I'll come tomorrow"
5. "Why is it cheaper online?"

Comment your score out of 5. Bonus points if you heard all five before lunch. 😄""",
"#businessownerlife #smallbusinessowner #retaillife #businesshumour"),

P("w0-05","2026-12-20T19:00:00+05:30","Myth buster","PRICE",
[dict(t="big",tag="Myth vs fact",kicker="Myth: \u201cGetting a website made is expensive\u201d",title="From \u20B97,999.",accent="Not a fortune.",body="Our Business Website plan includes design, hosting, SSL, basic SEO and support. And you see a free preview before you pay anything.",hook="Comment PRICE for all 3 plans")],
"""Myth: "Getting a website built is very expensive." ❌

Fact: our Business Website plan starts at ₹7,999, with design, hosting, SSL, basic SEO and support included.

You also see a free personalised preview before paying anything, pay 50% to start and the rest only after you approve. And the website is yours.

Comment PRICE and we'll DM you all three plans with what each one includes. 👇""",
"""Myth: "Getting a website built is very expensive." ❌

Fact: our Business Website plan starts at ₹7,999, with design, hosting, SSL, basic SEO and support included.

You also see a free personalised preview before paying anything, pay 50% to start and the rest only after you approve. And the website is yours.

All three plans and what each includes 👉 https://websitemaderight.com

📲 WhatsApp +91 94672 80004 for your free preview""",
"#websiteforbusiness #affordablewebsite #smallbusinessindia #digitalindia"),
]
json.dump(posts, open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "posts.json"), "w"), indent=1, ensure_ascii=False)
print(len(posts))
