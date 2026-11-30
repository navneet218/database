"""Add a daily batch to the Gliped tracker files.

Usage (run from batches/):
    python3 add_batch.py DATE BATCH WORKDIR

WORKDIR holds three inputs for the batch:
    bNN_candidates.txt  Region|Name|Role|Company|City|Trigger|YYYY-MM|SourceURL
    bNN_enrich.txt      name|email|status|linkedin|note|method
    bNN_hand.py         defines H (per-lead research dicts) and ENN (name -> (subject, body))

Writes batchNN_data.py, and appends to emails_data.py, contacts.csv and
../gliped-crm-processed-tracker.csv. Each append is guarded so a rerun is safe.
"""
import csv
import importlib
import io
import re
import sys
import urllib.parse

DATE, BATCH, S = sys.argv[1], sys.argv[2], sys.argv[3]
N = int(BATCH)
sys.path.insert(0, S)
hand = importlib.import_module(f"b{N}_hand")
H, E = hand.H, getattr(hand, f"E{N}")

KEYS = ["name", "role", "company", "region", "city", "url", "confirmed", "trigger", "trigger_date",
        "source", "pattern", "last_post", "activity", "angle", "score", "connect", "dm", "teardown", "notes"]

cands = [l.rstrip("\n").split("|") for l in open(f"{S}/b{N}_candidates.txt") if l.strip()]
leads = []
for reg, name, role, co, city, trig, tdate, src in cands:
    h = H[name]
    url = h.get("url") or "https://www.linkedin.com/search/results/people/?keywords=" + urllib.parse.quote(f"{name} {co}")
    leads.append(dict(name=name, role=h.get("role", role), company=co, region=reg, city=city, url=url,
                      confirmed=h.get("confirmed", False), trigger=trig, trigger_date=tdate, source=src,
                      pattern=h["pattern"], last_post=h["last_post"], activity=h["activity"], angle=h["angle"],
                      score=h["score"], connect=h["connect"], dm=h["dm"], teardown=h["teardown"], notes=h["notes"]))

regions = []
for l in leads:
    if l["region"] not in regions:
        regions.append(l["region"])
day = DATE.split("-")
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
label = f"{int(day[2])} {months[int(day[1]) - 1]} {day[0]}"
out = [f'"""Batch {BATCH} lead data ({label}): {len(leads)} leads from India, MENA and the US with a fresh trigger and visible signs of needing a founder voice. Personal-branding, ghostwriting and PR firms excluded."""\n',
       f'DATE = "{DATE}"', f'BATCH = "{BATCH}"', "",
       "# confirmed = LinkedIn profile matched to this person through their own indexed posts or a Prospeo match on name and company.",
       "# When False, the URL is a people-search link and the profile must be confirmed before sending.",
       "LEADS = ["]
for reg in regions:
    out.append(f"    # ---------------- {reg} ----------------")
    for l in [x for x in leads if x["region"] == reg]:
        parts = [f"{k}={l[k]!r}" for k in KEYS]
        out.append("    dict(" + ",\n         ".join(parts) + "),")
out.append("]\n")
open(f"batch{BATCH}_data.py", "w").write("\n".join(out))

s = open("emails_data.py").read()
if f"Batch {BATCH} " not in s:
    marker = "}\n\n\ndef render"
    block = f"    # ---------------- Batch {BATCH} ({label}) ----------------\n" + "".join(
        f"    {n!r}: ({sub!r},\n        {b!r}),\n" for n, (sub, b) in E.items())
    assert marker in s
    s = s.replace(marker, block + marker, 1)
    open("emails_data.py", "w").write(s)

existing = {r["name"] for r in csv.DictReader(open("contacts.csv"))}
buf = io.StringIO()
w = csv.writer(buf)
for line in open(f"{S}/b{N}_enrich.txt"):
    if not line.strip():
        continue
    name, email, status, li, note, method = (line.rstrip("\n").split("|") + [""] * 6)[:6]
    if name not in existing:
        w.writerow([name, email, status, method, note])
if buf.getvalue():
    with open("contacts.csv", "a", newline="") as f:
        f.write(buf.getvalue())


def slug(p):
    return re.sub(r"[^a-z]+", "-", p.lower()).strip("-")


def tier(sc):
    return "warm-priority" if sc >= 60 else ("warm" if sc >= 40 else "nurture")


raw = open("../gliped-crm-processed-tracker.csv").read()
if f"{DATE},{BATCH}," not in raw:
    buf = io.StringIO()
    w = csv.writer(buf)
    for l in leads:
        w.writerow([DATE, BATCH, l["name"], l["url"], l["region"], l["company"], l["role"], l["trigger"][:90],
                    slug(l["pattern"]), l["last_post"], l["score"], tier(l["score"]), "queued", l["notes"]])
    with open("../gliped-crm-processed-tracker.csv", "a", newline="") as f:
        f.write(buf.getvalue())
print("ok", len(leads))
