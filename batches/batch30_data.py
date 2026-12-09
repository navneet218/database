"""Batch 30 lead data (9 Dec 2026): 1 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-09"
BATCH = "30"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- India ----------------
    dict(name='Rajan Bajaj',
         role='Founder & CEO',
         company='slice',
         region='India',
         city='Bengaluru',
         url='https://www.linkedin.com/in/rajanbajaj',
         confirmed=True,
         trigger='New round announced 8 Dec (reported as $100M at about Rs 5,300 Cr post-money; first tranche said to have closed in Sept); slice now operates as a small finance bank',
         trigger_date='2026-12',
         source='https://theterminal.space/startups/slice-100m-two-tranches-570m-valuation-profit-multiple',
         pattern='Not indexed',
         last_post='',
         activity='Profile matched by Prospeo (headline: Founder, Executive Director, slice). Ex-Flipkart product; earlier founded Mesh Internet. slice is now an RBI-regulated small finance bank with 2,000+ staff. Round details conflict: Entrackr carries a company line that slice grew net worth through profits without fresh capital for two years, while YourStory says a first tranche closed in September 2026. Searches could not confirm the round directly.',
         angle='A fintech that became a bank has to earn trust from depositors, regulators and hires all at once. A founder voice that explains how a UPI-first bank works builds that trust in a way ads cannot.',
         score=40,
         connect="Hi Rajan, congrats on slice's new round.\nTaking a card startup all the way to a bank is a rare path in Indian fintech.\nWould be good to connect.",
         dm="Thanks for connecting, Rajan.\nDepositors and senior hires both want to know the people behind a new bank.\nIs a founder voice on LinkedIn part of slice's plan this year?",
         teardown='Fintech to bank journey; how UPI-first banking works; hiring senior bankers and engineers.',
         notes='Verified email. Large regulated bank (2,000+ staff): founder comms likely run through a comms or compliance team, so offer to work alongside them. Round details conflict, so the email does not cite an amount. Lower score for that reason. Confirm last post before sending.'),
]
