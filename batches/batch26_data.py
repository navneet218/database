"""Batch 26 lead data (3 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-03"
BATCH = "26"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- India ----------------
    dict(name='Sukesh Shetty',
         role='Founder & CEO',
         company='Away AI',
         region='India',
         city='Bengaluru',
         url='https://www.linkedin.com/search/results/people/?keywords=Sukesh%20Shetty%20Away%20AI',
         confirmed=False,
         trigger='$1.1M seed led by IndiaQuotient (AI flight booking and travel platform, started 2026)',
         trigger_date='2026-12',
         source='https://newsbytesapp.com/news/business/bengaluru-startup-away-ai-raises-11-million-led-by-indiaquotient/tldr',
         pattern='Not indexed',
         last_post='',
         activity="No confirmed profile found. Ex-Cleartrip. Away AI started in 2026 and was profiled by YourStory Hindi. Round reported by NewsBytes on 2 Dec; YourStory's profile did not mention funding.",
         angle='Travellers and airline partners trust a founder who knows travel from the inside. Sharing what years at Cleartrip taught about cheap fares gives Away AI a voice the big OTAs lack.',
         score=40,
         connect="Hi Sukesh, congrats on Away AI's seed round with IndiaQuotient.\nAI that helps people pick the right flight is a useful idea.\nWould be good to connect.",
         dm="Thanks for connecting, Sukesh.\nYour Cleartrip years are a story travellers and partners would follow.\nIs a founder voice on LinkedIn part of how you'll grow Away AI?",
         teardown='Confirm profile; travel-industry insight from Cleartrip years; partner and hiring content.',
         notes='VERIFY PROFILE. No email found. Very early (started 2026, $1.1M seed): may suit the teardown offer. Confirm last post before sending.'),
    # ---------------- US ----------------
    dict(name='Simon Rufer',
         role='Co-founder & CEO',
         company='CoFlo Medical',
         region='US',
         city='Cambridge',
         url='https://www.linkedin.com/search/results/people/?keywords=Simon%20Rufer%20CoFlo%20Medical',
         confirmed=False,
         trigger='$6M seed led by J2 Ventures (delivery platform for high-viscosity injectable biologics)',
         trigger_date='2026-12',
         source='https://www.finsmes.com/2026/12/coflo-medical-raises-6m-in-seed-funding.html',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found. Chief business officer Jayaprakash and chairman Varanasi named in coverage. FinSMEs lists Cambridge, MA; Dealroom says San Francisco. Valuation and full syndicate not disclosed.',
         angle='Pharma partners choose drug-delivery platforms whose founders they trust technically. A CEO explaining why high-viscosity biologics need a new kind of injection builds that trust early.',
         score=40,
         connect="Hi Simon, congrats on CoFlo Medical's $6M seed.\nRethinking the injection for high-viscosity drugs is a real need.\nWould be good to connect.",
         dm="Thanks for connecting, Simon.\nPharma partners will be looking at CoFlo after this round.\nIs a founder voice on LinkedIn part of how you'll reach them?",
         teardown='Confirm profile; drug-delivery science explained plainly; pharma partner content.',
         notes='VERIFY PROFILE. No email found. Location conflict (Cambridge vs San Francisco). Confirm last post before sending.'),
]
