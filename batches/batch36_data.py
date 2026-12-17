"""Batch 36 lead data (17 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-17"
BATCH = "36"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- India ----------------
    dict(name='Lokesh Kabdal',
         role='Co-founder & CEO',
         company='VyomIC',
         region='India',
         city='Bengaluru',
         url='https://www.linkedin.com/in/lokesh-kabdal-227110146',
         confirmed=True,
         trigger='New round led by Rainmatter with Speciale Invest, BYT Capital, DeVC and GVFL (reported as $11.5M) for a private LEO navigation satellite constellation',
         trigger_date='2026-12',
         source='https://technwz.com/startup-funding-news-shine-doppel',
         pattern='Not indexed',
         last_post='',
         activity="Profile matched by Prospeo (headline: Co-founder & CEO at VyomIC, IIT Madras, Avishkar Hyperloop, NSRCEL IIM-B). Co-founders Vibhor Jain and Anurag Patil. The three led IIT Madras's Avishkar Hyperloop team, then ran a 60-drone fleet as AeroDome before pivoting to satellite navigation. Earlier: $1.6M pre-seed (Speciale, 2025) and an IN-SPACe grant for atomic clocks. Team of about 19.",
         angle='Defence, telecom and mapping buyers need to trust a startup building navigation satellites. A young CEO explaining why India needs its own positioning system, and what it takes to build one, would reach those buyers and the engineers VyomIC needs to hire.',
         score=50,
         connect="Hi Lokesh, congrats on VyomIC's new round led by Rainmatter.\nBuilding an Indian alternative to GPS is a bold project.\nWould be good to connect.",
         dm="Thanks for connecting, Lokesh.\nDefence and telecom buyers will be watching VyomIC now.\nIs a founder voice on LinkedIn part of how you'll reach them and hire engineers?",
         teardown='Hyperloop to satellites story; why sovereign navigation matters; hiring space engineers.',
         notes='Verified email. Round amount ($11.5M) from daily roundups only, so the email names Rainmatter but not the amount. Prospeo lists the founder in Chennai and the company in Bengaluru. Confirm last post before sending.'),
    # ---------------- MENA ----------------
    dict(name='Ayman El-Sawy',
         role='Founder & CEO',
         company='Bokra',
         region='MENA',
         city='Cairo',
         url='https://www.linkedin.com/search/results/people/?keywords=Ayman%20El-Sawy%20Bokra',
         confirmed=False,
         trigger='Pre-Series A led by Sawari Ventures with Ventures Platform and Ingressive Capital (reported as $7.4M; pending FRA approval) for Sharia-compliant investment products',
         trigger_date='2026-12',
         source='https://www.arageek.com/en/egypts-bokra-raises-7-4m-pre-series-a-led-by-sawari-ventures-eyes-nigeria',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found. Founded Bokra in 2023. Earlier $4.6M pre-seed (DisrupTech, Apr 2024). 460,000 downloads, 300,000 sign-ups, EGP 3.5B assets under management. Round still needs Financial Regulatory Authority approval. Plans to expand into Nigeria. Only one outlet reports the $7.4M amount.',
         angle='Retail investors put savings into platforms whose founders they trust. A CEO explaining Sharia-compliant, asset-backed investing in plain words would build that trust in Egypt and in new markets like Nigeria.',
         score=40,
         connect="Hi Ayman, congrats on Bokra's pre-Series A led by Sawari Ventures.\nSharia-compliant investing for everyday savers is a real need.\nWould be good to connect.",
         dm="Thanks for connecting, Ayman.\nNew investors in Nigeria will not know Bokra yet.\nIs a founder voice on LinkedIn part of how you'll earn their trust?",
         teardown='Confirm profile; Sharia-compliant investing explained; Egypt to Nigeria expansion.',
         notes='VERIFY PROFILE. No email found. Amount from one outlet and the round awaits regulatory approval, so the messages cite neither. Confirm last post before sending.'),
]
