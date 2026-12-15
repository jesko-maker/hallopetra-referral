"""final.csv (status=senden) -> neue Resend-Audience mit Kontakt-Properties.
Aufruf: python3 upload_resend.py <final.csv> "<Audience-Name>" [--exclude company_id,...] [--limit N]"""
import csv, json, os, sys, time, urllib.request, urllib.error
KEY = [l.split("=", 1)[1].strip().strip('"') for l in open(os.path.expanduser("~/.resend.env")) if l.startswith("RESEND_API_KEY=")][0]
H = {"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "User-Agent": "newsletter-script"}
F = ("jr_h", "jr_sub", "jr_vorab", "jr_w1", "jr_l1", "jr_w2", "jr_l2", "jr_fn", "jr_link")


def call(m, u, p=None, tries=5):
    for i in range(tries):
        r = urllib.request.Request("https://api.resend.com" + u, data=json.dumps(p).encode() if p is not None else None, headers=H, method=m)
        try:
            return json.loads(urllib.request.urlopen(r).read() or b"{}")
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(1.5 * (i + 1)); continue
            return {"error": e.code, "body": e.read().decode()[:300]}
    return {"error": 429}


args = sys.argv[1:]
excl = set(args[args.index("--exclude") + 1].split(",")) if "--exclude" in args else set()
limit = int(args[args.index("--limit") + 1]) if "--limit" in args else None
rows = [r for r in csv.DictReader(open(args[0], encoding="utf-8"), delimiter=";") if r["status"] == "senden" and r["company_id"] not in excl]
if limit: rows = rows[:limit]
aud = call("POST", "/audiences", {"name": args[1]}); aid = aud["id"]; print("audience", aid, "kontakte", len(rows))
log = open(os.path.join(os.path.dirname(args[0]), f"upload_{aid}.log"), "w")
ok = err = 0
for i, r in enumerate(rows):
    c = call("POST", f"/audiences/{aid}/contacts", {"email": r["email"], "unsubscribed": False})
    cid = c.get("id")
    p = call("PATCH", f"/contacts/{cid}", {"properties": {k: r[k] for k in F}}) if cid else c
    if cid and "error" not in p: ok += 1; log.write(f"ok;{r['company_id']};{cid}\n")
    else: err += 1; log.write(f"err;{r['company_id']};{c};{p}\n")
    time.sleep(0.25)
    if i % 100 == 0: print(i, ok, err, flush=True)
print("fertig", aid, "ok", ok, "fehler", err)
