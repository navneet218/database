"""Batch 24 lead data (1 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-01"
BATCH = "24"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- India ----------------
    dict(name='Neeraj Khandelwal',
         role='Co-founder & CEO',
         company='Astrobase',
         region='India',
         city='Bengaluru',
         url='https://www.linkedin.com/search/results/people/?keywords=Neeraj%20Khandelwal%20Astrobase',
         confirmed=False,
         trigger='$75M Series A led by Peak XV with an ADIA subsidiary (reusable rockets and LOX-methane engines)',
         trigger_date='2026-11',
         source='https://techcrunch.com/2026/11/29/indias-astrobase-raises-75m-to-build-spacex-style-reusable-rockets/',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found. Co-founded CoinDCX; technical co-founder Devakumar Thammisetty (ex-ISRO propulsion). Earlier seed of $7M to $10M (2025). TechCrunch reports a valuation close to $500M. First orbital flight targeted for December 2028.',
         angle='Neeraj already has a public profile from CoinDCX. A rocket company needs years of patient trust from engineers, government and investors, and a steady founder voice on the build is how that trust compounds.',
         score=50,
         connect="Hi Neeraj, congrats on Astrobase's $75M Series A.\nGoing from crypto to reusable rockets is a bold second act.\nWould be good to connect.",
         dm='Thanks for connecting, Neeraj.\nEngineers and partners will follow Astrobase for years before the first launch.\nWould a steady founder voice on LinkedIn help keep them close?',
         teardown='Confirm profile; crypto-to-space story; engine milestones and hiring content.',
         notes='VERIFY PROFILE. No email found. Likely already visible from CoinDCX: pitch consistency and time saved over discovery. Confirm last post before sending.'),
    # ---------------- MENA ----------------
    dict(name='Omar Hagrass',
         role='Co-founder & CEO',
         company='Trella',
         region='MENA',
         city='Cairo',
         url='https://www.linkedin.com/search/results/people/?keywords=Omar%20Hagrass%20Trella',
         confirmed=False,
         trigger='$22M pre-Series C led by Beltone VC and Verod-Kepple with RAED Ventures and Maersk (freight platform expanding in Egypt, Saudi Arabia and UAE)',
         trigger_date='2026-11',
         source='https://disruptafrica.com/2026/11/30/egyptian-logistics-startup-trella-raises-22m-pre-series-c-funding-round/',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found. Co-founders Ali El Atrash (COO) and Pierre Saad (CTO). Earlier $42M Series A (2021). New round funds expansion in Egypt, Saudi Arabia and the UAE and its Bosla enterprise logistics software; Maersk participated.',
         angle="Expanding into Saudi Arabia and the UAE means meeting shippers who don't know Trella yet. A founder voice on freight and Red Sea rerouting gives them a reason to follow before the sales call.",
         score=50,
         connect="Hi Omar, congrats on Trella's pre-Series C.\nHaving Maersk in the round says a lot about where freight is heading.\nWould be good to connect.",
         dm="Thanks for connecting, Omar.\nShippers in Saudi Arabia and the UAE will be meeting Trella for the first time.\nIs a founder voice on LinkedIn part of how you'll reach them?",
         teardown='Confirm profile; freight and rerouting insight; Gulf expansion and Bosla content.',
         notes='VERIFY PROFILE. No email found. Confirm last post before sending.'),
]
