"""Batch 25 lead data (2 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-02"
BATCH = "25"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- India ----------------
    dict(name='Abhishek Upperwal',
         role='Founder & CEO',
         company='Soket AI',
         region='India',
         city='Bengaluru',
         url='https://www.linkedin.com/search/results/people/?keywords=Abhishek%20Upperwal%20Soket%20AI',
         confirmed=False,
         trigger='$27M seed led by IndiaAI Mission (about $6M equity, the rest compute support) with Bajaj Finserv and Pennant; launched the EKA-1 foundation model',
         trigger_date='2026-12',
         source='https://yourstory.com/2026/12/soketai-raises-27-million-seed-round-govt-india-ai-mission',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found. IISc Bengaluru background; speaks at Analytics India Magazine events. EKA-1 is a 26B-parameter model covering 22 Indian languages. Of the $27M, about $6M is equity and the rest IndiaAI Mission support, mostly compute. Investors include Finserv Intelligence (Bajaj), Pennant, Finvolve and India Accelerator.',
         angle="Building India's own foundation model puts Soket in a public debate about sovereign AI. A founder voice that explains the work plainly earns trust from government, enterprises and researchers.",
         score=50,
         connect="Hi Abhishek, congrats on Soket's seed round and the EKA-1 launch.\nA foundation model for all 22 Indian languages is a big step.\nWould be good to connect.",
         dm="Thanks for connecting, Abhishek.\nSovereign AI is a public debate, and Soket is now part of it.\nIs a regular founder voice on LinkedIn part of how you'll shape that conversation?",
         teardown='Confirm profile; sovereign AI point of view; EKA-1 milestones and research hiring content.',
         notes='VERIFY PROFILE. No email found. Headline $27M includes government compute support; email cites the round without the figure. Confirm last post before sending.'),
    # ---------------- US ----------------
    dict(name='Trey Benedict',
         role='Co-founder',
         company='Pure',
         region='US',
         city='Los Angeles',
         url='https://www.linkedin.com/search/results/people/?keywords=Trey%20Benedict%20Pure',
         confirmed=False,
         trigger='$12.5M Series A led by a16z (marketplace for precious metals and rare coins, YC)',
         trigger_date='2026-12',
         source='https://www.finsmes.com/2026/12/pure-raises-12-5m-in-series-a-funding.html',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed profile found. Co-founder David Gordillo; Y Combinator company. Founder roles (CEO) not confirmed. Round reported by FinSMEs on 1 Dec.',
         angle='Buyers of gold, silver and rare coins worry about trust and pricing. A founder who explains how Pure keeps prices transparent builds the confidence a new marketplace needs.',
         score=50,
         connect="Hi Trey, congrats on Pure's Series A with a16z.\nA transparent marketplace for coins and metals is overdue.\nWould be good to connect.",
         dm="Thanks for connecting, Trey.\nCollectors and dealers will be checking Pure out after this round.\nIs a founder voice on LinkedIn part of how you'll reach them?",
         teardown='Confirm profile and CEO; pricing transparency posts; dealer and collector content.',
         notes='VERIFY PROFILE. No email found. Confirm which co-founder is CEO. Confirm last post before sending.'),
]
