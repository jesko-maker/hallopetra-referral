"""Edgars CSV -> Versandliste mit allen Resend-Feldern je Betrieb (eine Vorlage für alle).
Aufruf: python3 prepare.py <edgar.csv> <out.csv>

Regeln (nach Persona-Tests 15.12.2026):
- Zahl 1: Anrufe. Bei Start ab Februar 2026: "seit eurem Start im <Monat>".
- Zahl 2:
  * Stunden nur, wenn groß UND gegen den Paketpreis tragfähig (Std >= 80 und Std x 30 EUR >= Jahrespreis)
  * sonst Anrufe außerhalb der Öffnungszeiten, wenn >= 30 und >= 15 % der Anrufe
  * sonst neue Anrufer mit Name, Nummer, Anliegen (>= 10)
  * sonst Termine (>= 5)
  * sonst Anrufe pro Werktag
- Neukunden (Start ab 1.9.): eigene Überschrift "Euer Start mit Petra.", Zahl 2 = Anrufe pro Werktag (keine Hochrechnung).
- "ordentlich geklingelt" nur ab 1.000 Anrufen.
"""
import csv, sys, datetime as dt, collections

END, START = dt.date(2026, 12, 13), dt.date(2026, 1, 1)
MON = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
PREIS = [("Teilzeit Plus", 999), ("Vollzeit", 1999), ("Teilzeit", 599), ("Midijob", 399), ("Minijob", 249), ("Stundenbasis", 149),
         ("Mittelständler", 499), ("Enterprise", 999), ("Betriebe", 199), ("Einzelkämpfer", 99), ("Team", 599)]


def de(n): return f"{n:,}".replace(",", ".")


def dez(x): return f"{x:.1f}".replace(".", ",").replace(",0", "")


def preis(paket):
    for k, v in PREIS:
        if k in paket: return v
    return 249


def werktage(von, bis):
    return sum(1 for i in range((bis - von).days + 1) if (von + dt.timedelta(i)).weekday() < 5)


rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter=";"))
cnt = collections.Counter(r["email"].strip().lower() for r in rows if r["email"].strip())
aktiv = lambda r: r["paket"] != "kein aktives Abo" and "gekündigt" not in r["paket"]
haupt = {}  # je Adresse nur der aktive Betrieb mit den meisten Anrufen
for r in rows:
    e = r["email"].strip().lower()
    if e and aktiv(r) and (e not in haupt or int(r["anrufe"]) > int(haupt[e]["anrufe"])): haupt[e] = r
out = []
for r in rows:
    a, s = int(r["anrufe"]), int(r["gespraechssekunden"])
    ao, nk, te = int(r["ausserhalb_oeffnungszeiten"]), int(r["neue_kontakte"] or 0), int(r["termine"] or 0)
    first = dt.date.fromisoformat(r["erster_anruf"][:10]); beginn = max(first, START)
    tage = (END - beginn).days + 1; std = round((s + a * 120) / 3600); pm = a / (tage / 30.44)
    pro_wt = a / max(1, werktage(beginn, END))
    neu = first >= dt.date(2026, 9, 1)
    unterjaehrig = first >= dt.date(2026, 2, 1)

    if neu:
        g, h = "C", "Euer Start<br/>mit Petra."
        sub = f"Seit {MON[first.month-1]} nimmt Petra eure Anrufe an.<br/>Hier ist eure erste Bilanz."
        vorab = "Zwei Zahlen aus euren ersten Wochen."
    else:
        g, h = "A", "Euer Jahr<br/>mit Petra."
        sub = ("2026 hat es bei euch ordentlich geklingelt.<br/>Petra hat mitgezählt." if a >= 1000
               else "Petra hat 2026 für euch abgehoben<br/>und nebenbei mitgezählt.")
        vorab = "Zwei Zahlen aus eurem Jahr."

    w1 = de(a)
    l1 = f"Anrufe seit eurem Start im {MON[first.month-1]}." if unterjaehrig else "Anrufe hat Petra für euch angenommen."
    fn = "Gezählt wurden eingehende Anrufe bis 13. Dezember 2026."
    if not neu and std >= 80 and std * 30 >= preis(r["paket"]) * 12:
        typ = "stunden"; w2 = f"rund {de(std)} Std."
        wochen = round(std / 40)
        l2 = f"Arbeitszeit hat sie euch abgenommen. Das sind rund {wochen} Arbeitswochen." if wochen >= 2 else "Arbeitszeit hat sie euch abgenommen."
        fn += " Die Arbeitszeit ist geschätzt aus Gesprächszeit und Nacharbeit."
    elif neu and pro_wt >= 2:
        typ = "werktag"; w2 = "rund " + dez(round(pro_wt, 1) if pro_wt < 10 else round(pro_wt)); l2 = "Anrufe pro Werktag hat Petra für euch übernommen."
    elif ao >= 30 and ao / a >= 0.15:
        typ = "ausserhalb"; w2 = de(ao); l2 = "davon kamen außerhalb eurer Öffnungszeiten."
    elif nk >= 10:
        typ = "kontakte"; w2 = de(nk); l2 = "neue Anrufer hat Petra mit Name, Nummer und Anliegen notiert."
    elif te >= 5:
        typ = "termine"; w2 = de(te); l2 = "Termine hat Petra direkt für euch gebucht."
    else:
        nf = int(r.get("notfaelle") or 0)
        best = max([(ao, "ausserhalb", "davon kamen außerhalb eurer Öffnungszeiten."), (nk, "kontakte", "neue Anrufer hat Petra mit Name, Nummer und Anliegen notiert."),
                    (te, "termine", "Termine hat Petra direkt für euch gebucht."), (nf, "notfaelle", "Notfälle hat Petra erkannt und an euch weitergegeben.")])
        if best[0] >= 5 and pro_wt < 2:
            typ, w2, l2 = best[1], de(best[0]), best[2]
        else:
            typ = "werktag"; w2 = "rund " + dez(round(pro_wt, 1)); l2 = "Anrufe pro Werktag hat Petra für euch übernommen."
    if g == "A" and typ != "stunden": g = "B"

    grund = ""
    e = r["email"].strip().lower()
    if not e: grund = "keine E-Mail/Link"
    elif cnt[e] > 1 and haupt.get(e) is not r: grund = f"Dublette, Hauptbetrieb: {haupt[e]['betrieb'] if e in haupt else '?'}"
    elif r["paket"] == "kein aktives Abo": grund = "kein aktives Abo"
    elif "gekündigt" in r["paket"]: grund = "gekündigt zum Laufzeitende"
    elif "taifun software" in r["betrieb"].lower() or e.endswith("@oneqrew.com"): grund = "Partner (TAIFUN/OneQrew)"
    elif "gebounct" in r.get("hinweis", ""): grund = "Adresse früher gebounct"
    elif "abbestellt" in r.get("hinweis", ""): grund = "INSIGHTS abbestellt (prüfen)"
    out.append(dict(company_id=r["company_id"], betrieb=r["betrieb"], email=e, gruppe=g, typ=typ,
                    jr_h=h, jr_sub=sub, jr_vorab=vorab, jr_w1=w1, jr_l1=l1, jr_w2=w2, jr_l2=l2, jr_fn=fn,
                    jr_link=r["magic_link"], anrufe=a, std=std, pro_monat=round(pm), paket=r["paket"],
                    hinweis=r.get("hinweis", ""), ausschluss=grund))
w = csv.DictWriter(open(sys.argv[2], "w", encoding="utf-8", newline=""), fieldnames=list(out[0]), delimiter=";")
w.writeheader(); w.writerows(out)
ok = [o for o in out if not o["ausschluss"]]
print("Gruppen:", collections.Counter(o["gruppe"] for o in ok)); print("Zahl 2:", collections.Counter(o["typ"] for o in ok))
print("Ausschluss:", collections.Counter(o["ausschluss"] for o in out))
