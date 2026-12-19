import json
HT_CORE = "#WebsiteMadeRight #smallbusinessindia #websitedesign #localbusiness #madeinindia"
def P(id, publish_at, pillar, keyword, slides, caption, caption_fb, tags, inspiration=""):
    t = "\n\n"+tags+" "+HT_CORE
    return dict(id=id, publish_at=publish_at, pillar=pillar, keyword=keyword, slides=slides,
                caption=caption.strip()+t, caption_fb=caption_fb.strip()+t, inspiration=inspiration)
D = lambda d,h: f"2026-12-{d:02d}T{h:02d}:00:00+05:30" if d>3 else f"2027-01-{d:02d}T{h:02d}:00:00+05:30"
WA = "https://wa.me/919467280004"
posts = [
# ---------- Mon 28 Dec ----------
P("w2-01", D(28,8), "Showcase (selling)", "JEWELLERY",
[dict(t="showcase", tag="Template site", title="\"Is this piece", accent="still available?\"",
  body="On our jewellery template, every piece has an \"Enquire about this piece\" button. The enquiry form opens with that piece already filled in, so you know exactly what they want.",
  site="Aurelle Jewellers", shot="aurelle", hook="Comment JEWELLERY for the link")],
"""No more "which one? the second photo? the gold one?" 😅

On our jewellery template website, every piece has its own "Enquire about this piece" button. Your customer taps it, and the enquiry form opens with that exact piece already filled in. Prices can stay "on request" if you prefer, and there's a "Call the showroom" button too.

Want to see it on your phone? Comment JEWELLERY and we'll DM you the link 💍
Websites starting from ₹7,999, with a free preview before you pay.""",
"""No more "which one? the second photo? the gold one?" 😅

On our jewellery template website, every piece has its own "Enquire about this piece" button. The enquiry form opens with that exact piece already filled in. Prices can stay "on request", and there's a "Call the showroom" button too.

See it on your phone 👉 https://jewellerystore.websitemaderight.com
Websites starting from ₹7,999, free preview before you pay: """+WA,
"#jewellerybusiness #jewellerystore #jewellerywebsite"),

P("w2-02", D(28,19), "Funny (non-selling)", "SALON, CLOTHING, JEWELLERY, FOOD, EYEWEAR",
[dict(t="bold", bg="#FFD84D", kicker="Customer:", title="\"थोड़ा कम करो ना,<br>regular customer हूँ\"",
  body="Also the customer: first time in the shop 🙂", emoji="🤝", hook="Comment your business type 😂")],
"""Regular customer, first visit. Classic. 😂

हर business owner ने ये line कम से कम 100 बार सुनी है।

What kind of business do you run? Comment SALON, CLOTHING, JEWELLERY, FOOD or EYEWEAR, and we'll DM you a website we made for businesses like yours 👇""",
"""Regular customer, first visit. Classic. 😂

हर business owner ने ये line कम से कम 100 बार सुनी है। Tag a business owner who gets it!

See the websites we make for small businesses 👉 https://websitemaderight.com""",
"#businessownerlife #businesshumour #shopkeeperlife #relatable",
"The \"customer says vs customer does\" meme format"),

# ---------- Tue 29 Dec ----------
P("w2-03", D(29,8), "Relatable (non-selling)", "PREVIEW",
[dict(t="notes", date="Tuesday 9:14 AM", title="Things I say 100 times a day 🙃",
  items=["हाँ जी, available है","Location भेज देता हूँ","कल तक पक्का हो जाएगा","Photo WhatsApp कर दो","Last price यही है जी 🙏"],
  body="(and then I say them again)", hook="Which number is you? Comment 👇")],
"""Business owner bingo, Notes app edition 📝

कौन सा number आप रोज़ सबसे ज़्यादा बोलते हो? Ours is definitely 5 😄

Comment your number. And if you'd like to see how a website can answer some of these for you, comment PREVIEW and we'll DM you how our free preview works.""",
"""Business owner bingo, Notes app edition 📝

कौन सा number आप रोज़ सबसे ज़्यादा बोलते हो? Ours is definitely 5 😄 Tell us in the comments!

Curious how a website can answer a few of these for you? 👉 https://websitemaderight.com""",
"#businessownerlife #smallbusinessowner #relatable #notesapp",
"Notes-app screenshot memes"),

P("w2-04", D(29,19), "Myth vs fact (selling)", "PRICE",
[dict(t="big", tag="Myth vs fact", kicker="Myth: “A website is only for big brands”",
  title="Built for", accent="small businesses.",
  body="Your boutique, salon or sweet shop can have its own website, starting from ₹7,999 with design, hosting, SSL, basic SEO and support included.",
  hook="Comment PRICE for our plans")],
"""Myth: "Website toh bade brands ke liye hota hai." ❌

Fact: small businesses need it even more. It's the one link where customers can see what you sell, your timings and how to reach you, any time of day.

Our websites start at ₹7,999 with design, hosting, SSL, basic SEO and support included. You see a free preview before you pay anything.

Comment PRICE and we'll DM you our plans 👇""",
"""Myth: "Website toh bade brands ke liye hota hai." ❌

Fact: small businesses need it even more. It's the one link where customers can see what you sell, your timings and how to reach you, any time of day.

Our websites start at ₹7,999 with design, hosting, SSL, basic SEO and support included, and you see a free preview before you pay 👉 https://websitemaderight.com""",
"#smallbusinessindia #websitedesign #mythvsfact #businesstips"),

# ---------- Wed 30 Dec ----------
P("w2-05", D(30,8), "Showcase (selling)", "SALON",
[dict(t="showcase", tag="Template site", title="Your next free slot,", accent="on the homepage.",
  body="On our salon template, the next free slot sits right at the top. Customers book online in a minute and pay at the salon after their visit. Fewer calls while you're holding the scissors ✂️",
  site="Salon Appointments, Mumbai", shot="salon", hook="Comment SALON for the link")],
""""Aaj koi slot free hai?" 📞 ...while you're in the middle of a haircut.

On our salon template website, the next free slot is the first thing customers see. They pick a service, book in a minute and pay at the salon after the visit. Your opening hours are right there too.

Comment SALON and we'll DM you the link to try it on your phone 💇‍♀️""",
""""Aaj koi slot free hai?" 📞 ...while you're in the middle of a haircut.

On our salon template website, the next free slot is the first thing customers see. They book in a minute and pay at the salon after the visit.

Try it on your phone 👉 https://salonbookings.websitemaderight.com""",
"#salonowner #salonbusiness #beautysalon #onlinebooking"),

P("w2-06", D(30,19), "Engagement (non-selling)", "SALON, CLOTHING, JEWELLERY, FOOD, EYEWEAR",
[dict(t="bold", bg="#FF8FB1", kicker="Business owner edition", title="Cash 💵 or UPI 📲?<br>Morning rush or evening rush?<br>चाय or coffee? ☕",
  size=78, body="Answer all three in the comments!", emoji="🤔", hook="Comment answers + business type")],
"""This or that, business owner edition 👀

1. Cash or UPI?
2. Morning rush or evening rush?
3. चाय or coffee?

Answer all three, and add your business type (SALON, CLOTHING, JEWELLERY, FOOD or EYEWEAR). We'll DM you a website we made for businesses like yours 😉""",
"""This or that, business owner edition 👀

1. Cash or UPI?
2. Morning rush or evening rush?
3. चाय or coffee?

Answer all three in the comments! 👇""",
"#thisorthat #businessownerlife #smallbusinessowner #engagement",
"\"This or that\" engagement posts"),

# ---------- Thu 31 Dec ----------
P("w2-07", D(31,8), "Interesting fact (non-selling)", "PREVIEW",
[dict(t="fact", kicker="Every second in India, about", big="9,500", title="UPI payments.",
  body="That's 24.72 billion payments in November 2026 alone, worth ₹31.13 lakh crore. Your customers are already very comfortable paying on their phones.",
  source="Source: NPCI data for November 2026, via Business Today (1 Dec 2026)", hook="Comment 📲 if you take UPI")],
"""Every second, India makes about 9,500 UPI payments. 🤯

In November 2026 alone that was 24.72 billion payments, worth ₹31.13 lakh crore (NPCI data). From chai stalls to jewellers, paying by phone is just normal now.

Does most of your business come in on UPI or cash? Tell us below 👇""",
"""Every second, India makes about 9,500 UPI payments. 🤯

In November 2026 alone that was 24.72 billion payments, worth ₹31.13 lakh crore (NPCI data). From chai stalls to jewellers, paying by phone is just normal now.

Does most of your business come in on UPI or cash? Tell us below 👇""",
"#upi #digitalindia #smallbusinessindia #didyouknow",
"Source: https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01"),

P("w2-08", D(31,19), "Funny (non-selling)", "PREVIEW",
[dict(t="notes", date="31 December, 11:58 PM", title="Business owner's 2027 resolutions ✨",
  items=["उधार बंद। (Okay, थोड़ा कम।)","Sunday छुट्टी 😴 (lol)","Stock register रोज़ update","Customers को \"ji\" बोलना, even at 9:59 PM","Accounts किसी और से नहीं, खुद देखूँगा"],
  body="Happy New Year! 🎉", hook="Comment your resolution 👇")],
"""Business owner's 2027 resolutions ✨ (let's see how long they last 😄)

Number 1 is the hardest, हम जानते हैं।

What's your business resolution for 2027? Comment it below. Happy New Year from all of us at WebsiteMadeRight! 🎉""",
"""Business owner's 2027 resolutions ✨ (let's see how long they last 😄)

Number 1 is the hardest, हम जानते हैं।

What's your business resolution for 2027? Comment it below. Happy New Year from all of us at WebsiteMadeRight! 🎉""",
"#newyear2027 #newyearresolution #businessownerlife #happynewyear",
"New Year resolution list memes"),

# ---------- Fri 1 Jan ----------
P("w2-09", D(1,8), "New Year (selling)", "PREVIEW",
[dict(t="cover", tag="New year", title="New year.", accent="Your own website.",
  body="Start 2027 with one link that shows what you sell, your timings and how to reach you. Starting from ₹7,999, and you see a free preview before you pay.",
  footl="Comment PREVIEW 👇")],
"""Happy New Year! 🎉

If "get a proper website" has been on your list for a while, let's make 2027 the year. One link for your products, timings, location and contact, that you can share everywhere.

How it works: we make a free preview of your website first. You pay 50% to start only if you like it, and the rest after you approve.

Comment PREVIEW and we'll DM you how to get yours 👇""",
"""Happy New Year! 🎉

If "get a proper website" has been on your list for a while, let's make 2027 the year. One link for your products, timings, location and contact.

We make a free preview first. You pay 50% to start only if you like it, and the rest after you approve. Message us 👉 """+WA,
"#newyear2027 #newbeginnings #smallbusinessindia #websitedesign"),

P("w2-10", D(1,19), "Funny (non-selling)", "PRICE",
[dict(t="chat", tag="1 January", title="New year,", accent="same customer 😅",
  msgs=[("in","Happy New Year ji! 🎉🎉"),("out","आपको भी! 😊 Happy New Year"),("in","New year offer क्या है?"),("out","Offer? 😅"),("in","Naya saal hai, kuch toh discount banta hai")],
  body="Some traditions never change.", hook="Comment PRICE 😄")],
"""New year, same customer 😅

"Naya saal hai, kuch toh discount banta hai" 🙃

P.S. Want to know our website prices? No bargaining needed, they're already fair 😄 Comment PRICE and we'll DM them to you.""",
"""New year, same customer 😅

"Naya saal hai, kuch toh discount banta hai" 🙃 Tag a business owner who's getting this message today!

Our website prices, no bargaining needed 😄 👉 https://websitemaderight.com""",
"#newyear2027 #businesshumour #customerchats #relatable",
"WhatsApp customer-chat memes"),

# ---------- Sat 2 Jan ----------
P("w2-11", D(2,8), "Process (selling)", "PREVIEW",
[dict(t="steps", tag="How it works", title="Your website in", accent="4 steps",
  steps=[("Tell us about your business","Message us on WhatsApp: what you sell, a few photos, your timings."),
         ("See a free preview","We make a preview of your website first. No payment yet."),
         ("Pay 50% to start","Only if you like it. We finish everything with your changes."),
         ("Go live","You approve, pay the rest, and your website is live. You own it.")],
  hook="Comment PREVIEW to start")],
"""How getting your website made with us works 👇

1. Tell us about your business on WhatsApp
2. We make a free preview of your website
3. You pay 50% to start, only if you like it
4. You approve, pay the rest, and you're live. The website is yours.

Hosting, SSL, basic SEO and support are included. Comment PREVIEW and we'll DM you the details.""",
"""How getting your website made with us works 👇

1. Tell us about your business on WhatsApp
2. We make a free preview of your website
3. You pay 50% to start, only if you like it
4. You approve, pay the rest, and you're live. The website is yours.

Start here 👉 """+WA,
"#websitedesign #smallbusinessindia #howitworks #businesswebsite"),

P("w2-12", D(2,19), "Engagement (non-selling)", "CLOTHING, SALON, FOOD, JEWELLERY, EYEWEAR",
[dict(t="bold", bg="#03233E", fg="#FFFFFF", kicker="Guess the business 👀", title="🧵 ✂️ 📏 👗",
  size=200, body="3 more: 💇‍♀️💅🪞 · 🍬🥛🔥 · 👓🔍😎", emoji="", hook="Comment your guesses 👇")],
"""Guess the business from the emojis 👀

1. 🧵 ✂️ 📏 👗
2. 💇‍♀️ 💅 🪞
3. 🍬 🥛 🔥
4. 👓 🔍 😎

Comment your answers in words (CLOTHING, SALON, FOOD, EYEWEAR...). Get one right and we'll DM you a website we made for that business 😉""",
"""Guess the business from the emojis 👀

1. 🧵 ✂️ 📏 👗
2. 💇‍♀️ 💅 🪞
3. 🍬 🥛 🔥
4. 👓 🔍 😎

Comment your answers! 👇""",
"#guessthebusiness #emojichallenge #smallbusinessindia #engagement",
"Emoji-guess engagement posts"),

# ---------- Sun 3 Jan ----------
P("w2-13", D(3,8), "Showcase (selling)", "EYEWEAR",
[dict(t="showcase", tag="Template site", title="Try the frames", accent="before you buy.",
  body="Our eyewear template has virtual try-on, \"Find my frames\", collections for women, men and kids, and live stock checks, all on the customer's phone.",
  site="mynewframes", shot="frames", hook="Comment EYEWEAR for the link")],
""""Ye frame mere face pe kaisa lagega?" 🤓

On our eyewear template website, customers can try frames virtually, use "Find my frames" to narrow things down, and browse collections for women, men and kids. Stock is checked live, so nobody orders something that's gone.

Comment EYEWEAR and we'll DM you the link to try it 👓""",
""""Ye frame mere face pe kaisa lagega?" 🤓

On our eyewear template website, customers can try frames virtually, use "Find my frames" and browse collections for women, men and kids. Stock is checked live.

Try it 👉 https://shop.mynewframes.com""",
"#eyewear #opticalstore #eyewearbusiness #virtualtryon"),

P("w2-14", D(3,19), "Relatable (non-selling)", "SALON, CLOTHING, JEWELLERY, FOOD, EYEWEAR",
[dict(t="bold", bg="#9FEBD0", kicker="Sunday for a business owner:", title="Shop: closed 🔒<br>Phone: very open 📱",
  size=92, body="\"Bhaiya kal kitne baje khuloge?\" 🙃", emoji="😮‍💨", hook="Comment your business type")],
"""Sunday = shop closed, phone very open 📱😮‍💨

"Bhaiya kal kitne baje khuloge?" Sound familiar?

Comment your business type (SALON, CLOTHING, JEWELLERY, FOOD or EYEWEAR) and we'll DM you a website we made for businesses like yours, with your timings right on the homepage 😉""",
"""Sunday = shop closed, phone very open 📱😮‍💨

"Bhaiya kal kitne baje khuloge?" Sound familiar? Tag a business owner who never really gets a Sunday off!""",
"#sundayvibes #businessownerlife #relatable #smallbusinessowner",
"\"Expectation vs reality\" day-off memes"),
]
json.dump(posts, open("week2.json","w"), indent=1, ensure_ascii=False)
print(len(posts))
