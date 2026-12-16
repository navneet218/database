"""Batch 35 lead data (16 Dec 2026): 1 leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""

DATE = "2026-12-16"
BATCH = "35"

# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.
# When False, the URL is a people-search link and the profile must be confirmed before sending.
LEADS = [
    # ---------------- MENA ----------------
    dict(name='Sohaib Khan',
         role='Co-founder & CEO',
         company='Hazen.ai',
         region='MENA',
         city='Makkah',
         url='https://www.linkedin.com/in/drsohaibkhan',
         confirmed=True,
         trigger='Series A led by IMPACT46 (reported by Wamda on 14 Dec; one tracker says $8M) for AI traffic safety cameras used by governments',
         trigger_date='2026-12',
         source='https://goachronicle.com/saudi-road-safety-startup-hazen-ai-raises-series-a-led-by-impact46/',
         pattern='Not indexed',
         last_post='',
         activity="Profile matched by Prospeo (headline: CEO @ Hazen.ai, computer vision, road safety). Former chair of computer science at LUMS, associate professor at Umm Al-Qura, research director at KACST and Wadi Makkah. Co-founders Saleh Basalamah, Anas Basalamah and Muhammad Khurram Amin. Earlier backers: Wa'ed (seed 2019, follow-on 2021). Team of about 43. Sells VistaPRO AI cameras to cities, police and road authorities.",
         angle='Hazen.ai sells to governments and road authorities, which buy from people they trust. A professor-turned-CEO explaining what AI shows about road deaths would reach transport officials and smart-city leaders across the Gulf and beyond.',
         score=50,
         connect="Hi Sohaib, congrats on Hazen.ai's Series A led by IMPACT46.\nUsing computer vision to cut road deaths is work that matters.\nWould be good to connect.",
         dm='Thanks for connecting, Sohaib.\nTransport officials and smart-city teams decide slowly and on trust.\nIs a founder voice on LinkedIn part of how Hazen.ai reaches them?',
         teardown='Professor to founder; what traffic AI reveals about road safety; smart-city and government buyer content.',
         notes='Verified email. Amount ($8M) from one tracker only and CB Insights does not list IMPACT46, so the email names IMPACT46 but no amount. Base listed as Makkah by Prospeo. Confirm last post before sending.'),
]
