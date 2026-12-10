"""Batch 31 lead data (10 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-10"
BATCH = "31"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- India ----------------
    dict(name='Harini Rajagopalan',
         role='Co-founder',
         company='Basil',
         region='India',
         city='Bengaluru',
         url='https://www.linkedin.com/in/r-harini',
         confirmed=True,
         trigger='Series A led by Vertex Ventures SEA & India with Prime Venture Partners (YourStory daily roundup, 9 Dec: Rs 60 Cr); kids lunchbox and essentials brand',
         trigger_date='2026-12',
         source='https://yourstory.com/2026/12/startup-news-and-updates-daily-roundup-december-9-2026',
         pattern='Not indexed',
         last_post='',
         activity='Profile matched by Prospeo (headline: Co-founder, Basil, INSEAD MBA). Ex-Amazon head of product management, ex-Johnson & Johnson brand manager, past Product School speaker. Co-founder Mahesh Muraleedharan. Rs 36 Cr ARR, 1.5 lakh+ families, targeting Rs 100 Cr ARR by FY27. Pre-Series A ($2M, Prime) earlier in 2026. Team of about 33; hiring across leadership and product.',
         angle='Basil is hiring leaders and expanding into bags and bottles. A co-founder who ran product at Amazon and brands at J&J writing about building a kids brand would draw senior hires, retail partners and working parents.',
         score=50,
         connect="Hi Harini, congrats on Basil's Series A with Vertex and Prime.\nGoing from lunchboxes to a full kids brand in two years is quick work.\nWould be good to connect.",
         dm="Thanks for connecting, Harini.\nBasil is hiring leaders while it grows into new categories.\nIs a founder voice on LinkedIn part of how you'll find them?",
         teardown='Amazon and J&J to founder; building a premium kids brand in India; hiring leaders.',
         notes='Verified email (BounceBan). Series A amount (Rs 60 Cr) from one YourStory roundup only, so the email does not cite it. Mahesh Muraleedharan is the other co-founder. Confirm last post before sending.'),
    # ---------------- US ----------------
    dict(name='Momčilo Mrkaić',
         role='Co-founder & CEO',
         company='Hoid',
         region='US',
         city='San Francisco',
         url='https://www.linkedin.com/search/results/people/?keywords=Mom%C4%8Dilo%20Mrkai%C4%87%20Hoid',
         confirmed=False,
         trigger='$7.8M seed led by Inovo.vc with Triatomic Capital and a16z Speedrun (agentic compiler that tunes AI inference for any chip)',
         trigger_date='2026-12',
         source='https://siliconangle.com/2026/12/07/no-more-manual-tuning-hoid-raises-7-8m-to-automate-ai-model-optimization-for-non-nvidia-chips/',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found. Co-founders Pavle Padjin and Vladimir Zeljković. Team includes ex-Tenstorrent and Databricks engineers; offices in San Francisco and Belgrade. Supports NVIDIA and AMD today. No public benchmarks yet. Dealroom lists different backers (Transpose Platform, 5QV), which conflicts with other coverage.',
         angle='AI infra buyers pick tools they trust technically. A CEO writing plainly about why inference tuning is the bottleneck in the chip race would reach ML platform leads and chip makers before the first benchmark ships.',
         score=50,
         connect="Hi Momčilo, congrats on Hoid's $7.8M seed led by Inovo.\nTuning inference for any chip is a real bottleneck.\nWould be good to connect.",
         dm="Thanks for connecting, Momčilo.\nML platform leads will want proof before they try Hoid.\nIs a founder voice on LinkedIn part of how you'll build that trust?",
         teardown='Confirm profile; why inference tuning is the bottleneck; Tenstorrent and Databricks lessons; benchmark updates.',
         notes='VERIFY PROFILE. No email found. Belgrade and San Francisco team. Name has diacritics; check spelling in any message. Confirm last post before sending.'),
]
