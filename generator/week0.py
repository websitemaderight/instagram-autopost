import json
HT_CORE = "#websitemaderight #smallbusinessindia #websitedesign #localbusiness #madeinindia"
def P(id, publish_at, pillar, slides, caption, tags):
    return dict(id=id, publish_at=publish_at, pillar=pillar, slides=slides, caption=caption.strip()+"\n\n"+tags+" "+HT_CORE)
posts = [
P("w0-01","2026-12-18T23:40:00+05:30","Hello (non-selling)",[dict(t="big",tag="Hello",kicker="Nice to meet you",title="Websites for",accent="India's small shops.",body="We're websitemaderight. We design websites for boutiques, jewellers, salons, sweet shops and more. Follow along for tips, a few laughs and the sites we build.",soft="Follow for tips and a few laughs")],
"""Hello, Instagram! 👋

We're websitemaderight, a small studio that builds websites for Indian small businesses: boutiques, jewellers, salons, sweet shops, eyewear stores and more.

This page won't be all sales. Expect quick tips, shop-owner humour you'll relate to, and a look at the websites we design.

Follow along, and tell us in the comments what kind of business you run. 👇""","#smallbusiness #shopowner #indianbusiness #entrepreneurindia"),
P("w0-02","2026-12-19T08:00:00+05:30","Funny (non-selling)",[dict(t="chat",tag="Relatable",title="Every shop owner's",accent="DMs, every day.",msgs=[("in","Hi"),("in","Price?"),("in","Price pls"),("in","pp"),("out","It's in the caption 🙂"),("in","Available in red?")],body="Somewhere, a shop owner is typing the price for the 100th time today.",soft="Tag a shop owner who gets this 😄")],
"""Yeh chat har shop owner ke phone mein hai. 😅

"Price?" "Price pls" "pp"… aur jab aap batate ho, toh "red mein milega?"

Tag that one friend who runs a shop and replies to this all day. 👇""","#shopownerlife #smallbusinesslife #relatable #businesshumour"),
P("w0-03","2026-12-19T19:00:00+05:30","Showcase",[dict(t="showcase",tag="Boutique",title="Pick a size,",accent="check out.",body="Customers browse suits by style, choose a ready size or made to measure, and check out from the bag. No DMs needed.",site="The Drape Room, Jaipur",shot="drape")],
"""What if your customers could shop your boutique the way they shop on big apps? 🛍️

The Drape Room is one of our template websites. Customers browse by style (anarkali, sharara, palazzo and more), pick a ready size or made to measure, add to bag and check out with online payment.

No "price please?" and no back-and-forth to confirm sizes.

Want to see your boutique like this? We'll design a free homepage preview first, with no payment and no obligation.

📲 WhatsApp +91 94672 80004""","#boutique #boutiqueowner #ethnicwear #boutiquewebsite #onlinestore"),
P("w0-04","2026-12-20T08:00:00+05:30","Engagement (non-selling)",[dict(t="list",tag="Shop owner bingo",title="How many have",accent="you heard?",items=["\u201cLast price?\u201d","\u201cIs this available?\u201d on a SOLD post","\u201cSend more pics\u201d, then silence","\u201cI'll come tomorrow\u201d","\u201cWhy is it cheaper online?\u201d"],soft="Comment your score 👇")],
"""Shop owner bingo! 🎯 How many of these have you heard this week?

1. "Last price?"
2. "Is this available?" on a post that says SOLD
3. "Send more pics"… then silence
4. "I'll come tomorrow"
5. "Why is it cheaper online?"

Comment your score out of 5. Bonus points if you heard all five before lunch. 😄""","#shopownerlife #smallbusinessowner #retaillife #businesshumour"),
P("w0-05","2026-12-20T19:00:00+05:30","Myth buster",[dict(t="big",tag="Myth vs fact",kicker="\u201cA website will cost me lakhs\u201d",title="From \u20B97,999",accent="for year one.",body="Our Business Website plan includes design, hosting, SSL and support for the first year. And you see a free preview before you pay anything.")],
"""Myth: "A proper website will cost me lakhs." ❌

Fact: our Business Website plan starts at ₹7,999 for the first year, with design, hosting, SSL and support included.

You also see a free personalised preview before paying anything, pay 50% to start and the rest only after you approve. And the website is yours.

📲 WhatsApp +91 94672 80004 for your free preview""","#websiteforbusiness #affordablewebsite #smallbusinessindia #digitalindia"),
]
json.dump(posts, open("/home/user/ig/week0.json","w"), indent=1, ensure_ascii=False)
print(len(posts))
