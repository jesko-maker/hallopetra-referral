"""Testmails an TEST_TO, je Eintrag in testauswahl.json (echte Werte + Magic Link).
Aufruf: TEST_TO=... python3 send_tests.py <testauswahl.json>"""
import json, os, sys, urllib.request, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = [l.split("=", 1)[1].strip().strip('"') for l in open(os.path.expanduser("~/.resend.env")) if l.startswith("RESEND_API_KEY=")][0]
TO = os.environ["TEST_TO"]
html = open(os.path.join(ROOT, "newsletter-jahresrueckblick-resend.html")).read()
for x in json.load(open(sys.argv[1], encoding="utf-8")):
    body = html
    for k in ("jr_w1", "jr_l1", "jr_w2", "jr_l2", "jr_link"):
        body = body.replace("{{{contact.%s}}}" % k, x[k].replace("&", "&amp;") if k == "jr_link" else x[k])
    body = body.replace("{{{RESEND_UNSUBSCRIBE_URL}}}", "https://hallopetra.de")
    payload = {"from": "Petra von HalloPetra <support@hallopetra.de>", "to": [TO], "reply_to": "support@hallopetra.de",
               "subject": f"[TEST {x['gruppe']} · {x['betrieb']}] Euer Jahr mit Petra ist da", "html": body}
    req = urllib.request.Request("https://api.resend.com/emails", data=json.dumps(payload).encode(),
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "User-Agent": "newsletter-script"})
    print(x["gruppe"], x["betrieb"], json.loads(urllib.request.urlopen(req).read()).get("id"))
    time.sleep(0.6)
