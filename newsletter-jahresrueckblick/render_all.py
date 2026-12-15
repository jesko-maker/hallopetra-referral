"""versand.csv + Resend-Abmeldungen -> final.csv (mit Status) + eine HTML-Datei je Empfänger (zur Prüfung).
Aufruf: python3 render_all.py <versand.csv> <resend_audiences.json> <outdir>"""
import csv, json, os, sys, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = open(os.path.join(ROOT, "newsletter-jahresrueckblick-resend.html")).read()
TPL = {"A": T, "B": T, "C": T}
FIELDS = ("jr_h", "jr_sub", "jr_vorab", "jr_w1", "jr_l1", "jr_w2", "jr_l2", "jr_fn")
OVERRIDE = {"9cc11386-2aa0-48e9-aa08-d1250aab5f4f": "m.wehrhahn@klimatherm.com"}  # Klimatherm: Newsletter nur an M. Wehrhahn
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter=";"))
unsub = {e for v in json.load(open(sys.argv[2])).values() for e, u in v.items() if u}
out = sys.argv[3]; os.makedirs(os.path.join(out, "html"), exist_ok=True)
final = []
for r in rows:
    if r["company_id"] in OVERRIDE: r["email"] = OVERRIDE[r["company_id"]]
    if not r["ausschluss"] and r["email"] in unsub: r["ausschluss"] = "in Resend abgemeldet"
    r["status"] = "senden" if not r["ausschluss"] else "raus"
    html = TPL[r["gruppe"]]
    for k in FIELDS:
        html = html.replace("{{{contact.%s}}}" % k, r[k])
    html = html.replace("{{{contact.jr_link}}}", r["jr_link"].replace("&", "&amp;"))
    left = re.findall(r"\{\{\{contact\.[a-z_0-9]+\}\}\}", html)
    r["rest_platzhalter"] = ",".join(left)
    open(os.path.join(out, "html", r["company_id"] + ".html"), "w").write(html)
    final.append(r)
w = csv.DictWriter(open(os.path.join(out, "final.csv"), "w", encoding="utf-8", newline=""), fieldnames=list(final[0]), delimiter=";")
w.writeheader(); w.writerows(final)
from collections import Counter
print(Counter((r["status"], r["gruppe"]) for r in final)); print(Counter(r["ausschluss"] for r in final))
print("Rest-Platzhalter:", sum(1 for r in final if r["rest_platzhalter"]))
