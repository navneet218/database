"""Batch 39 lead data (22 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-22"
BATCH = "39"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- India ----------------
    dict(name='Shivam Chandak',
         role='Co-founder',
         company='WealthQ',
         region='India',
         city='Bengaluru',
         url='https://www.linkedin.com/search/results/people/?keywords=Shivam%20Chandak%20WealthQ',
         confirmed=False,
         trigger='Rs 22 Cr (about $2.4M) seed led by Chiratae Ventures with Zeropearl VC (AI personal finance platform for families; first external round)',
         trigger_date='2026-12',
         source='https://entrackr.com/exclusive/exclusive-wealthq-raises-rs-22-cr-in-seed-round-led-by-chiratae-ventures-12921429',
         pattern='Not indexed',
         last_post='',
         activity="No confirmed profile found. Co-founder Anmol Sinha. Founded 2026; this seed is the first external round. Chiratae invested about Rs 16 Cr through two funds and Zeropearl about Rs 5.81 Cr (RoC filing via Entrackr). Founders keep about 67%. Post-money about Rs 96 Cr is Entrackr's estimate.",
         angle='People trust a personal finance app when they trust its founders. A brand-new company with no track record needs that trust built in public, and LinkedIn is where hires and early partners will look first.',
         score=40,
         connect="Hi Shivam, congrats on WealthQ's seed round led by Chiratae.\nAI that helps families manage money is a big space.\nWould be good to connect.",
         dm='Thanks for connecting, Shivam.\nA new finance app has to earn trust before users hand over their data.\nIs a founder voice on LinkedIn part of how WealthQ plans to do that?',
         teardown='Confirm profile; how Indian families manage money; building trust as a new fintech; hiring.',
         notes='VERIFY PROFILE. No email found. Very early (founded 2026), so may suit the teardown offer. Confirm last post before sending.'),
    # ---------------- US ----------------
    dict(name='Benoit Scherrer',
         role='Co-founder & CEO',
         company='Quantivly',
         region='US',
         city='Somerville',
         url='https://www.linkedin.com/search/results/people/?keywords=Benoit%20Scherrer%20Quantivly',
         confirmed=False,
         trigger='Series A led by Health Enterprise Partners (FinSMEs: $7.5M) for radiology operations analytics',
         trigger_date='2026-12',
         source='https://www.finsmes.com/2026/12/quantivly-raises-7-5m-in-series-a-funding.html',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found. Co-founder Robert MacDougall (Chief Commercial Officer). Earlier $3M seed (2023, per CB Insights). Series A amount and lead from FinSMEs only; other sources did not confirm. Platform helps radiology departments make data-driven operational decisions.',
         angle='Radiology leaders and hospital operations heads buy analytics from people who understand their pressure points. A CEO writing about what scanner and staffing data reveals would reach them directly.',
         score=50,
         connect="Hi Benoit, congrats on Quantivly's Series A.\nBetter data for radiology operations is a real need.\nWould be good to connect.",
         dm='Thanks for connecting, Benoit.\nRadiology leaders are under pressure on capacity and staffing.\nIs a founder voice on LinkedIn part of how Quantivly reaches them?',
         teardown='Confirm profile; what radiology operations data shows; capacity and staffing insights.',
         notes='VERIFY PROFILE. No email found. Round from FinSMEs only, so messages name no amount or lead. Confirm last post before sending.'),
]
