"""Desktop-App Countdown, Mail am 02.12.2026 (1 Tag vor Release Do 03.12., 12:00).
Ausgabe: newsletter-desktop-1-tag-resend.html (GitHub-Bild-URLs) + -preview-local.html (base64)."""
import base64, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GH = "https://raw.githubusercontent.com/jesko-maker/hallopetra-referral/main/"
DESK = "https://app.hallopetra.de/desktop?email={{{contact.email}}}"
VIDEO_THUMB = "https://resend-attachments.s3.amazonaws.com/shTznOLhi1c5HqnKLAz8g7/1cffc675-77b9-41a8-8cb2-653865bc4a3c"
F = "font-family:Arial,Helvetica,sans-serif"
INK, MUT, BLUE = "#0f1a3c", "#47546c", "#2b45d4"
PRE = "Gib Petra vom Handy einen Auftrag. Sie erledigt ihn an deinem Büro-PC."


def sp(h):
    return f'<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr><td style="height:{h}px;line-height:{h}px;font-size:1px">&nbsp;</td></tr></table>'


def p(text, size=16, lh=25, color=MUT, extra=""):
    return f'<p style="margin:0;padding:0;{F};font-size:{size}px;line-height:{lh}px;color:{color};{extra}">{text}</p>'


def eyebrow(text, color="#77839a"):
    return p(text, 11, 18, color, "font-weight:bold;letter-spacing:1.8px")


def bubble(text, me=True):
    bg, fg, align = (BLUE, "#ffffff", "right") if me else ("#eef1fb", INK, "left")
    rad = "16px 16px 4px 16px" if me else "16px 16px 16px 4px"
    return (f'<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr><td align="{align}">'
            f'<table border="0" cellpadding="0" cellspacing="0" role="presentation" style="max-width:440px"><tr>'
            f'<td style="background-color:{bg};border-radius:{rad};padding:12px 16px;{F};font-size:15px;line-height:22px;color:{fg};text-align:left">{text}</td>'
            f'</tr></table></td></tr></table>')


def feat(num, title, text):
    return (f'<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr>'
            f'<td valign="top" style="width:46px;padding-top:12px;{F};font-size:15px;line-height:24px;font-weight:bold;color:{BLUE};letter-spacing:1px">{num}</td>'
            f'<td valign="top" style="border-top:1px solid #dfe5f3;padding-top:0">'
            f'{sp(12)}{p(title, 17, 24, INK, "font-weight:bold")}{sp(4)}{p(text, 15, 23)}</td></tr></table>')


def build(img_src):
    head = f"""<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html lang="de"><head><meta content="width=device-width" name="viewport"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/>
<meta name="x-apple-disable-message-reformatting"/><meta name="color-scheme" content="light"/><meta name="supported-color-schemes" content="light"/>
<meta content="telephone=no,address=no,email=no,date=no,url=no" name="format-detection"/>
<title>Morgen startet Petra Desktop</title>
<style>@media screen and (max-width:684px){{table.wrap{{width:100%!important;max-width:100%!important}} .pad{{padding-left:20px!important;padding-right:20px!important}} .h1{{font-size:33px!important;line-height:38px!important}}}}</style>
</head><body style="background-color:#eef1fb;margin:0;padding:0">
<div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0">{PRE}{'&#847;&zwnj;&nbsp;' * 60}</div>
<table border="0" width="100%" cellpadding="0" cellspacing="0" role="presentation" bgcolor="#eef1fb"><tr><td align="center" style="padding:24px 12px;background-color:#eef1fb">
<table class="wrap" align="center" width="660" border="0" cellpadding="0" cellspacing="0" role="presentation" style="width:660px;max-width:100%;border-collapse:collapse">"""

    hero = f"""<tr><td class="pad" bgcolor="#e6ecfc" style="padding:30px;background-color:#e6ecfc;border-radius:24px 24px 0 0">
<table border="0" cellpadding="0" cellspacing="0" role="presentation"><tr>
<td style="width:52px"><img alt="Petra" height="42" width="42" src="{GH}petra-face-nobg.png" style="display:block;border:0;height:42px;width:42px;border-radius:50%"/></td>
<td style="{F};font-size:23px;font-weight:bold;color:{INK};line-height:30px">Hallo<span style="color:{BLUE}">Petra</span></td></tr></table>
{sp(24)}{eyebrow("MORGEN · DONNERSTAG · 12:00 UHR", BLUE)}{sp(12)}
<p class="h1" style="margin:0;padding:0;{F};font-size:39px;line-height:43px;color:{INK};letter-spacing:-1.3px;font-weight:bold">Morgen setzt sich Petra<br/>an deinen<br/><span style="color:{BLUE}">Computer.</span></p>
{sp(18)}{p("Am Telefon ist sie schon für dich da, auf dem Handy auch. Morgen um 12 Uhr startet Petra Desktop. Dann erledigt sie Aufgaben direkt an deinem Büro-PC, auch wenn du gar nicht im Büro bist.")}
</td></tr>
<tr><td bgcolor="#2b45d4" style="padding:0;background-color:#2b45d4;line-height:0;font-size:0">
<img alt="Petra schaut neugierig durch eine Lupe: Noch 1 Tag" src="{img_src}" width="660" style="display:block;border:0;width:100%;max-width:660px;height:auto"/></td></tr>
<tr><td class="pad" bgcolor="#2b45d4" style="padding:18px 30px 22px;background-color:#2b45d4">
{p("Noch 1 Tag.", 30, 36, "#ffffff", "font-weight:bold;letter-spacing:-0.8px")}
{p("Donnerstag, 3. Dezember, 12:00 Uhr · für Windows und Mac", 15, 23, "#d7dfff")}
</td></tr>"""

    main = f"""<tr><td class="pad" bgcolor="#ffffff" style="padding:32px 30px;background-color:#ffffff">
{eyebrow("SO SIEHT DAS AUS")}{sp(10)}
{p("Du bist auf der Baustelle.<br/>Petra sitzt am Büro-PC.", 27, 33, INK, "font-weight:bold;letter-spacing:-0.5px")}{sp(16)}
{p("Ein Angebot muss raus, aber du stehst gerade im Heizungskeller. Du schreibst Petra in der App:")}{sp(16)}
{bubble("Leg in TAIFUN das Angebot für Familie Schneider an. Heizungstausch, Artikel HZ-100 bis HZ-400.")}{sp(10)}
{bubble("<strong>Erledigt am Büro-PC.</strong> Das Angebot für Familie Schneider liegt in TAIFUN bereit, vier Positionen. Nicht gedruckt, nicht verschickt.", me=False)}{sp(18)}
{p("Petra sucht den Kunden, legt das Angebot Position für Position an, so wie du es auch machen würdest, und meldet sich im selben Chat zurück. Du prüfst es nur noch und schickst es raus.")}{sp(14)}
{p("<strong style='color:#0f1a3c'>TAIFUN ist nur ein Beispiel.</strong> Petra klickt und tippt in deinen Programmen wie ein Mensch, auch in Software ohne Schnittstelle, in Word, Excel und in deinen Ordnern.")}{sp(22)}
<a href="{DESK}#video" target="_blank" style="text-decoration:none"><img alt="Video ansehen: Auftrag vom Handy, Petra arbeitet am Büro-PC. 1 Minute 10 Sekunden." src="{VIDEO_THUMB}" width="600" style="display:block;border:0;width:100%;max-width:600px;height:auto;border-radius:14px"/></a>
{sp(10)}<p style="margin:0;padding:0;{F};font-size:14px;line-height:22px;text-align:center;color:{INK}">&#9654; <a href="{DESK}#video" target="_blank" style="color:{BLUE};text-decoration:none;font-weight:bold">Ganzes Video ansehen (1:10)</a></p>
{sp(34)}{eyebrow("WAS PETRA AM RECHNER SONST NOCH MACHT")}{sp(8)}
{feat("01", "Dateien finden und sortieren", "„Such mir alle Rechnungen von Müller raus und leg sie in einen Ordner.“ Petra findet, öffnet, benennt um und räumt auf.")}
{sp(8)}{feat("02", "Sprechen statt tippen", "Taste halten, sprechen, loslassen. Der Text steht sauber in Outlook, Word oder deiner Branchensoftware, mit euren Fachbegriffen.")}
{sp(8)}{feat("03", "Fragen, was auf dem Bildschirm steht", "„Was will der Kunde in dieser Mail? Schreib eine Antwort.“ Petra kennt deine Anrufe, Kontakte und Termine. Den Text fügt sie erst ein, wenn du ihn bestätigst.")}
{sp(28)}
<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr><td bgcolor="#f4f6fc" style="background-color:#f4f6fc;border-radius:14px;padding:18px 20px">
{p("Gut zu wissen", 14, 21, INK, "font-weight:bold")}{sp(4)}
{p("Petra arbeitet nur, wenn du ihr einen Auftrag gibst, und schickt nichts von selbst ab. Damit sie am Büro-PC loslegen kann, muss der Rechner an und entsperrt sein. Die Desktop-App gehört zu Petra 2.0.", 14, 22)}
</td></tr></table>
{sp(26)}
<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr><td align="center" bgcolor="#2b45d4" style="background-color:#2b45d4;border-radius:12px;padding:17px 18px;text-align:center">
<a href="{DESK}" target="_blank" style="color:#ffffff;text-decoration:none;display:block;{F};font-size:16px;line-height:22px;font-weight:bold">Jetzt vorbestellen und morgen dabei sein &rarr;</a></td></tr></table>
{sp(12)}{p("Mit Vorbestellung schalten wir dir Petra Desktop direkt zum Start frei.", 12, 19, "#77839a", "text-align:center")}
</td></tr>"""

    foot = f"""<tr><td class="pad" bgcolor="#eef1fb" style="padding:30px;background-color:#eef1fb">
{p("Viele Grüße<br/><strong>Jesko</strong>", 15, 24, INK)}{sp(18)}
{p("Fragen? Antworte einfach auf diese Mail,<br/>wir lesen jede Antwort persönlich.", 13, 21, "#62708b")}{sp(28)}
{p('HalloPetra · Monbijouplatz 2, 10178 Berlin, Deutschland<br/>Du erhältst diese E-Mail als Kunde oder ehemaliger Kunde von HalloPetra.<br/><a href="{{{RESEND_UNSUBSCRIBE_URL}}}" target="_blank" style="color:#62708b;text-decoration:underline">Abmelden</a>', 11, 18, "#77839a")}
</td></tr></table></td></tr></table></body></html>"""
    return head + hero + main + foot


def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


if __name__ == "__main__":
    html = build(GH + "desktop-countdown-1-tag.jpg")
    assert "–" not in html.split("<body")[1], "Gedankenstrich im Text"
    open(os.path.join(ROOT, "newsletter-desktop-1-tag-resend.html"), "w").write(html)
    import urllib.request
    loc = build(b64(os.path.join(ROOT, "desktop-countdown-1-tag.jpg"), "image/jpeg"))
    loc = loc.replace(GH + "petra-face-nobg.png", b64(os.path.join(ROOT, "petra-face-nobg.png"), "image/png"))
    thumb = urllib.request.urlopen(VIDEO_THUMB).read()
    loc = loc.replace(VIDEO_THUMB, "data:image/png;base64," + base64.b64encode(thumb).decode())
    open(os.path.join(ROOT, "newsletter-desktop-1-tag-preview-local.html"), "w").write(loc)
    print("ok", len(html))
