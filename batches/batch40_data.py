"""Batch 40 lead data (23 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-23"
BATCH = "40"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- MENA ----------------
    dict(name='Abdulmajeed Alaskar',
         role='Founder & CEO',
         company='Moneymoon',
         region='MENA',
         city='Riyadh',
         url='https://www.linkedin.com/in/aalaskar',
         confirmed=True,
         trigger="SAR 23M (about $6M) Series A led by SIB Capital's S60 Ventures with Aljazira Capital (Sharia-compliant peer-to-peer lending)",
         trigger_date='2026-12',
         source='https://www.wamda.com/2026/12/saudi-arabia-moneymoon-raises-6-million-scale-p2p-lending',
         pattern='Not indexed',
         last_post='',
         activity='Profile matched by Prospeo (headline: Founder at moneymoon, financial innovation). Ex-SME Bank director of FP&A, ex-Royal Commission for Riyadh City, ex-NEOM FP&A manager, ex-EY auditor. Earlier $2.9M pre-Series A (Core Vision, Sept 2025). SAMA-licensed. Team of about 25. Funds go to AI credit scoring and small personal financing products.',
         angle='P2P lending only works when both borrowers and investors trust the platform. A founder with a banking and NEOM finance background explaining how Sharia-compliant P2P lending works would build that trust in public.',
         score=50,
         connect="Hi Abdulmajeed, congrats on Moneymoon's Series A led by SIB Capital.\nSharia-compliant P2P lending is a big opening in Saudi Arabia.\nWould be good to connect.",
         dm='Thanks for connecting, Abdulmajeed.\nBorrowers and investors both need to trust a new lending platform.\nIs a founder voice on LinkedIn part of how Moneymoon earns that trust?',
         teardown='SME Bank and NEOM to founder; how P2P lending works under Sharia; AI credit scoring explained.',
         notes='Verified email. Regulated fintech, so posts may need compliance review; offer to work within that. Confirm last post before sending.'),
    dict(name='Zeid Husban',
         role='Co-founder & CEO',
         company='SPICE',
         region='MENA',
         city='Riyadh',
         url='https://www.linkedin.com/search/results/people/?keywords=Zeid%20Husban%20SPICE',
         confirmed=False,
         trigger='$10M pre-seed with Sukna Ventures, 500 Global and Palm Ventures (company press release; dining credit platform for restaurants)',
         trigger_date='2026-12',
         source='https://menafn.com/1112151686/SPICE-Saudi-Arabias-home-for-dining-out-raises-USD-10-million-pre-seed-round-to-expand-across-the-region',
         pattern='Not indexed',
         last_post='',
         activity="No confirmed profile found. Co-founders Wadi Hawi (COO) and Yousef Sawalha (CTO). Launched Nov 2025; Sharia-compliant model that pre-buys future dining credit instead of lending to restaurants. Round amount and investors come from the company's own press release; no independent coverage found.",
         angle='Restaurant owners and diners both need to understand a new funding model. A CEO explaining how dining credit works would reach restaurateurs and investors across the Gulf.',
         score=50,
         connect="Hi Zeid, congrats on SPICE's pre-seed round.\nFunding restaurants through dining credit is a fresh idea.\nWould be good to connect.",
         dm='Thanks for connecting, Zeid.\nRestaurant owners will want to understand dining credit before they sign.\nIs a founder voice on LinkedIn part of how SPICE explains it?',
         teardown='Confirm profile; how dining credit works; restaurant financing in the Gulf.',
         notes='VERIFY PROFILE. No email found. Round from company press release only, so messages cite no amount. Confirm last post before sending.'),
]
