"""Batch 42 lead data (25 Dec 2026): 2 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-25"
BATCH = "42"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- MENA ----------------
    dict(name='Jacques Marco',
         role='Founder & CEO',
         company='Axis',
         region='MENA',
         city='Cairo',
         url='https://www.linkedin.com/search/results/people/?keywords=Jacques%20Marco%20Axis',
         confirmed=False,
         trigger='$34.5M Series A led by the EBRD, co-led by Al Mada Ventures and SANAD Fund, with Endeavor Catalyst and Raba (CBE-licensed mobile wallet)',
         trigger_date='2026-12',
         source='https://www.wamda.com/2026/12/axis-raises-34-5-million-series-a-scale-digital-financial-services',
         pattern='Not indexed',
         last_post='',
         activity="No confirmed LinkedIn profile found. Founded Axis in 2021 with CTO Ahmed Ragab (Nada Abdelnour also listed as co-founder). Earlier co-founded Raseedy, Egypt's first independent mobile wallet. Listed as a contributor on The Flip (African fintech publication) and interviewed by Ahram Online; pieces not read. Axis is CBE-licensed, has about one million users and processed 200M+ transactions Jan to Oct 2026. Total funding $42.5M.",
         angle='Axis competes with telecom wallets for everyday users and SMEs. A founder who has built two Egyptian wallets already writes and gives interviews; regular LinkedIn posts would carry that thinking to partners, regulators and hires.',
         score=50,
         connect="Hi Jacques, congrats on Axis's Series A led by the EBRD.\nTwo mobile wallets in Egypt, Raseedy then Axis, is quite a run.\nWould be good to connect.",
         dm="Thanks for connecting, Jacques.\nYou already write and speak about Egypt's wallet market.\nIs LinkedIn part of how you plan to reach partners and hires after the round?",
         teardown='Confirm profile; Raseedy to Axis; what a wallet needs to beat telecom wallets in Egypt.',
         notes='VERIFY PROFILE. No email found. Already writes (The Flip contributor), so pitch distribution and consistency, not writing. One source spells the round $35M; most say $34.5M. Confirm last post before sending.'),
    # ---------------- US ----------------
    dict(name='Rahul Iyer',
         role='Co-founder & CEO',
         company='Spectral Labs',
         region='US',
         city='San Francisco',
         url='https://www.linkedin.com/search/results/people/?keywords=Rahul%20Iyer%20Spectral%20Labs',
         confirmed=False,
         trigger='Came out of stealth with $27M total: $20M Series A led by Khosla Ventures plus $7M seed led by Pebblebed; launched Quartz, AI agents for CAD',
         trigger_date='2026-12',
         source='https://techstartups.com/2026/12/15/spectral-labs-emerges-from-stealth-with-27m-to-automate-engineering-design-with-ai-agents',
         pattern='Not indexed',
         last_post='',
         activity='No confirmed LinkedIn profile found (common name). Co-founders Pranav Parthasarathy (CTO and President) and Rohan Iyer. Founded 2022; team of about 15 with backgrounds at Meta, Autodesk Research, Samsung Research and CMU. Came out of stealth on 15 Dec with Quartz, a CAD environment for AI agents. Company says Quartz passed the Certified SOLIDWORKS Professional exam (company claim). Dealroom reports the Series A as $20M; the $27M figure is the total.',
         angle='A company that spent years in stealth has no public story yet. Mechanical engineers and hardware buyers will want to hear from the CEO before they trust AI agents with their CAD work.',
         score=50,
         connect='Hi Rahul, congrats on Spectral Labs coming out of stealth with Khosla backing.\nAI agents for CAD is a sharp bet.\nWould be good to connect.',
         dm='Thanks for connecting, Rahul.\nAfter years in stealth, most engineers are meeting Spectral Labs for the first time.\nIs a founder voice on LinkedIn part of how you plan to reach them?',
         teardown='Confirm profile; why CAD is ready for agents; building in stealth since 2022.',
         notes='VERIFY PROFILE. No email found. Messages cite no amount because sources split $20M Series A vs $27M total. Confirm last post before sending.'),
]
