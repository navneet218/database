"""Batch 41 lead data (24 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-24"
BATCH = "41"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- MENA ----------------
    dict(name='Anand Nagaraj',
         role='Co-founder & CEO',
         company='CredibleX',
         region='MENA',
         city='Abu Dhabi',
         url='https://www.linkedin.com/in/anand-nagaraj-bb30503',
         confirmed=True,
         trigger='Closed Series A with Citi (via Citi SPRINT, its first GCC investment) joining Mubadala and Further Ventures; Citi amount undisclosed (embedded SME finance, ADGM-regulated)',
         trigger_date='2026-12',
         source='https://www.wamda.com/2026/12/citi-backs-uae-fintech-crediblex-series-round',
         pattern='Not indexed',
         last_post='',
         activity='Profile matched by Prospeo (headline: Fintech CEO | 2X Founder | SME Financing). Ex-Citi SVP and Middle East product head for nine years, then co-founder and CEO of Invoice Bazaar (2016 to 2023). Co-founded CredibleX in 2023 with Hassan Reda and Ahmad Malik. Team of about 40 to 50. Earlier part of the Series A led by Mubadala. Coverage quotes the CEO only through press releases; no own posts found in search.',
         angle='Embedded SME lending depends on partner platforms trusting the lender. A second-time founder with a Citi background explaining how SMEs get working capital inside the tools they already use would reach partners and SME owners in the UAE.',
         score=50,
         connect='Hi Anand, congrats on closing the Series A with Citi joining Mubadala.\nEmbedded SME finance in the UAE is a space I follow.\nWould be good to connect.',
         dm='Thanks for connecting, Anand.\nCredibleX grows through partner platforms, and partners back lenders they know.\nIs a founder voice on LinkedIn part of how you win those partners?',
         teardown='Citi to founder and back to Citi as an investor; second-time founder lessons from Invoice Bazaar; how embedded SME finance works.',
         notes='Verified email. Regulated lender (ADGM), so posts may need compliance review; offer to work within that. Citi amount undisclosed, so messages cite no figure. Close date differs by source (8 or 11 Dec). Confirm last post before sending.'),
    dict(name='Muhammad Khalid',
         role='Founder & CEO',
         company='AIREV',
         region='MENA',
         city='Abu Dhabi',
         url='https://www.linkedin.com/search/results/people/?keywords=Muhammad%20Khalid%20AIREV',
         confirmed=False,
         trigger='Strategic investment from B Capital, its first in a UAE-headquartered company; terms undisclosed (agentic AI platform OnDemand)',
         trigger_date='2026-12',
         source='https://www.wamda.com/2026/12/b-capital-makes-uae-investment-debut-airev',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found; name appears as both Muhammad and Muhammed. Co-founded AIREV in 2023 with Dr. Youssef Youssef and Kayaan Unwalla; earlier founded School Hack. Builds OnDemand, an agentic AI platform. Earlier backers include Core42, Venturewave Capital, Titian Capital and Terra Invest. Founder told Wamda the valuation is $220M; single source, kept out of messages.',
         angle='Enterprises buying agentic AI want to know the people behind it. A founder who went from a student app to a B Capital-backed AI company has a story buyers and hires in the Gulf would follow.',
         score=50,
         connect="Hi Muhammad, congrats on B Capital's investment in AIREV.\nAgentic AI out of Abu Dhabi is worth watching.\nWould be good to connect.",
         dm='Thanks for connecting, Muhammad.\nEnterprise buyers want to know who is behind an AI platform before they commit.\nIs a founder voice on LinkedIn part of how AIREV earns that?',
         teardown='Confirm profile; student app to AI company; what agentic AI means for Gulf enterprises.',
         notes='VERIFY PROFILE. No email found. Terms undisclosed, so messages cite no amount. Confirm last post before sending.'),
]
