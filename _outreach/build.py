"""Builds the cold-outreach emails for ברכת הנשיא from leads.json.

Outputs emails.json, emails.csv, and outreach.html (a review page).
Fill SENDER below once, then rerun: python3 build.py
"""
import csv, json, html, pathlib

HERE = pathlib.Path(__file__).parent
SENDER = {
    "name": "שי הירש",
    "business": "ברכת הנשיא · בית תוכנה לעסקים",
    "phone": "053-331-9072",
    "site": "birkat-hanasi.co.il",
    "address": "אהבת אדם 88, כפר יונה",
}

PROOF = {
    "קליניקות": "לדוגמה, בניתי את קליניק-פל: יומן פגישות ותיקי מטופלים לקליניקות טיפול, עם סיכום פגישה שנכתב מעצמו.",
    "משרדים": "לדוגמה, בניתי את קלסר: מערכת שמרכזת את כל המסמכים של כל תיק במקום אחד, מראה מה עוד חסר ומזכירה למי שצריך להשלים.",
    "default": "לדוגמה, בניתי את ליד פל, מערכת לרשת של סוחרים וחנויות סלולר: כל הלידים, העסקאות וההתחשבנות במקום אחד, בלי אקסלים ובלי לרדוף אחרי הודעות.",
}

GENERIC = ("העסק", "המרפאה", "הקליניקה", "החנות", "המרכז", "המועדון", "הדוג'ו", "בית הספר", "המשרד", "הסטודיו", "המוסך")

def pre(letter, word):
    """Hebrew prefix letter. Adds a hyphen before a Latin-script name (ב-MY ROOM)
    and absorbs the definite article after ב/ל (ל + המרכז = למרכז)."""
    if word[:1].isascii():
        return letter + "-" + word
    if letter in "בל" and word in GENERIC and word.startswith("ה"):
        return letter + word[1:]
    return letter + word

def subject(l):
    return f"פרסומת | שאלה קצרה על {l['topic']} {pre('ב', l['fit'])}" if l["fit"] not in GENERIC \
        else f"פרסומת | שאלה קצרה על {l['topic']}"

def body(l):
    s = SENDER
    return f"""{l['greet']}

שמי שי הירש, ואני גר בכפר יונה. אני בונה תוכנות מותאמות לעסקים קטנים ובינוניים כאן בשרון, כדי לחסוך את העבודה הידנית שחוזרת כל יום.

{l['obs']}

{PROOF.get(l.get('proof', l['cat']), PROOF['default'])} עוד מערכות שבניתי אפשר לראות ב-{s['site']}.

אני לא שולח הצעה בלי רשות. אם זה רלוונטי, השיבו "כן" ואשלח 4–5 שאלות קצרות על איך זה עובד אצלכם היום. לפי התשובות אבנה הדמיה של מערכת שמותאמת {pre('ל', l['fit'])}, שאפשר לפתוח בטלפון ולנסות, בלי התחייבות.

תודה,
{s['name']}
{s['business']}
{s['phone']} | {s['site']}
{s['address']}

---
קיבלתם מייל זה כי הכתובת מפורסמת באתר העסק. זו פנייה חד-פעמית: אם לא תשיבו, לא אפנה שוב. להסרה, השיבו "הסר".
"""

leads = json.loads((HERE / "leads.json").read_text())
emails = [{**l, "subject": subject(l), "body": body(l)} for l in leads]
(HERE / "emails.json").write_text(json.dumps(emails, ensure_ascii=False, indent=1))
with open(HERE / "emails.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["קטגוריה", "עסק", "עיר", "מייל", "מקור", "נושא", "גוף"])
    for e in emails:
        w.writerow([e["cat"], e["name"], e["city"], e["email"], e["source"], e["subject"], e["body"]])

page = (HERE / "page_template.html").read_text()
data = json.dumps([{k: e[k] for k in ("id", "cat", "name", "city", "email", "source", "subject", "body")} for e in emails], ensure_ascii=False)
(HERE / "outreach.html").write_text(page.replace("/*DATA*/[]", data.replace("</", "<\\/")))
print(len(emails), "emails built")

# English, French and Russian leads (leads_multilingual.json, templates in i18n.py).
# Same flow, separate outputs, so the Hebrew files above never change.
# A lead without a verified email, or with "hold", is listed but gets no email.
import sys; sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
from i18n import LANGS

def i18n_email(l):
    t = LANGS[l["lang"]]
    kind, _, d = l["listed"].partition(":")
    f = {**l, "site": f"{SENDER['site']}/{l['lang']}/", "listed": t["listed"][kind].format(dir=d),
         "proof": t["proof"].get(l.get("proof", l["cat"]), t["proof"]["default"])}
    return {**l, "from_name": t["from_name"], "subject": t["subject"].format(**f), "body": t["body"].format(**f)}

ml = json.loads((HERE / "leads_multilingual.json").read_text())
ready = [i18n_email(l) for l in ml if l["email"] and not l.get("hold")]
held = [l for l in ml if not l["email"] or l.get("hold")]
(HERE / "emails_multilingual.json").write_text(json.dumps(ready, ensure_ascii=False, indent=1))
with open(HERE / "emails_multilingual.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["שפה", "קטגוריה", "עסק", "עיר", "מייל", "מקור", "נושא", "גוף"])
    for e in ready:
        w.writerow([e["lang"], e["cat"], e["name"], e["city"], e["email"], e["source"], e["subject"], e["body"]])
data = json.dumps([{"id": e["id"], "cat": LANGS[e["lang"]]["label"], "name": e["name"], "city": e["city"],
                    "email": e["email"], "source": e["source"], "subject": e["subject"], "body": e["body"]}
                   for e in ready], ensure_ascii=False)
(HERE / "outreach_multilingual.html").write_text(
    page.replace("/*DATA*/[]", data.replace("</", "<\\/"))
        .replace("<h1>פניות ראשונות לעסקים בשרון</h1>", "<h1>פניות ראשונות באנגלית, בצרפתית וברוסית</h1>")
        .replace(page[page.index('<div class="note">'):page.index('</div>', page.index('<div class="note">')) + 6],
                 '<div class="note"><strong>אף מייל מהרשימה הזו עוד לא נשלח.</strong> כל אחד מחכה לאישור של שי. השולח מופיע כ-Shay Hirsh | Birkat Hanasi, והקישור מוביל לגרסת האתר בשפת המייל.</div>')
        .replace('class="body"', 'class="body" dir="auto"').replace("<dd>${esc(d.subject)}", '<dd dir="auto">${esc(d.subject)}'))
print(len(ready), "multilingual emails built;", len(held), "held:", ", ".join(l["id"] for l in held))
