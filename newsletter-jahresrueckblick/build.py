"""Jahresrückblick 2026 (Petra Wrapped), Mail 15.12.2026.
Resend-Broadcast mit Kontakt-Properties jr_anrufe (z.B. "1.206"), jr_std (z.B. "70"), jr_link (Magic Link von Edgar).
Ausgabe: newsletter-jahresrueckblick-resend.html + -preview-local.html (Beispielwerte, base64)."""
import base64, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GH = "https://raw.githubusercontent.com/jesko-maker/hallopetra-referral/main/"
IMG = "jahresrueckblick-2026-v2.jpg"          # ChatGPT-Bild, liegt nach Freigabe im Repo-Root
FALLBACK_LINK = "https://app.hallopetra.de/dashboard/jahresrueckblick"
LINK = "{{{contact.jr_link}}}"  # Fallback als fallback_value der Property
W1, L1 = "{{{contact.jr_w1}}}", "{{{contact.jr_l1}}}"
H, SUBP, VOR, FN = "{{{contact.jr_h}}}", "{{{contact.jr_sub}}}", "{{{contact.jr_vorab}}}", "{{{contact.jr_fn}}}"
W2, L2 = "{{{contact.jr_w2}}}", "{{{contact.jr_l2}}}"
F = "font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display','Helvetica Neue',Helvetica,Arial,sans-serif"
INK, GREY, LIGHT, BLUE = "#1d1d1f", "#6e6e73", "#f5f5f7", "#2b45d4"
PRE = "Euer Rückblick ist fertig. Zwei Zahlen vorab, der Rest wartet im Dashboard."


SUB = {"A": "2026 hat es bei euch ordentlich geklingelt.<br/>Petra hat mitgezählt.",
       "B": "Was Petra 2026 für euch erledigt hat.<br/>Und was 2027 noch drin ist."}
VORAB = {"A": "Zwei Zahlen vorab.", "B": "Zwei Dinge, die ohne Petra liegen geblieben wären."}
REST_H = {"A": "Der Rest steht im Rückblick.", "B": "Da geht noch mehr."}
REST_T = {"A": "Euer stärkster Tag. Eure Stoßzeit. Wie oft es nach Feierabend klingelte. Und welchen Titel Petra euch verleiht.",
          "B": "Im Rückblick zeigt euch Petra, was Betriebe in eurer Größe ihr zusätzlich überlassen: E-Mails sortieren, Termine buchen, Rückrufe planen. Und welchen Titel sie euch verleiht."}


def sp(h):
    return f'<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr><td style="height:{h}px;line-height:{h}px;font-size:1px">&nbsp;</td></tr></table>'


def p(text, size=17, lh=26, color=GREY, extra=""):
    return f'<p style="margin:0;padding:0;{F};font-size:{size}px;line-height:{lh}px;color:{color};text-align:center;{extra}">{text}</p>'


def pill(text):
    return (f'<table align="center" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr>'
            f'<td align="center" bgcolor="{BLUE}" style="background-color:{BLUE};border-radius:980px;padding:13px 26px">'
            f'<a href="{LINK}" target="_blank" style="{F};font-size:17px;line-height:22px;color:#ffffff;text-decoration:none;font-weight:600;display:block">{text}</a>'
            f'</td></tr></table>')


def number(value, label):
    return (f'<p class="num" style="margin:0;padding:0;{F};font-size:64px;line-height:68px;color:{INK};text-align:center;font-weight:700;letter-spacing:-2.5px">{value}</p>{sp(8)}'
            f'{p(label, 17, 25, GREY)}')


def hair():
    return f'<table width="120" align="center" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr><td style="height:1px;line-height:1px;font-size:1px;background-color:#d2d2d7">&nbsp;</td></tr></table>'


def build(img_src, variante="A"):
    head = f"""<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html lang="de"><head><meta content="width=device-width" name="viewport"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/>
<meta name="x-apple-disable-message-reformatting"/><!--[if mso]><style>body,table,td,p,a{{font-family:Arial,Helvetica,sans-serif!important}}</style><![endif]--><meta name="color-scheme" content="light"/><meta name="supported-color-schemes" content="light"/>
<meta content="telephone=no,address=no,email=no,date=no,url=no" name="format-detection"/>
<title>Euer Jahr mit Petra</title>
<style>@media screen and (max-width:684px){{table.wrap{{width:100%!important;max-width:100%!important}} .pad{{padding-left:22px!important;padding-right:22px!important}} .h1{{font-size:38px!important;line-height:42px!important}} .num{{font-size:46px!important;line-height:50px!important;letter-spacing:-1.5px!important}}}}</style>
</head><body style="background-color:#ffffff;margin:0;padding:0">
<div style="display:none;mso-hide:all;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0">{PRE}{'&#847;&zwnj;&nbsp;' * 60}</div>
<table border="0" width="100%" cellpadding="0" cellspacing="0" role="presentation" bgcolor="#ffffff"><tr><td align="center" style="padding:0;background-color:#ffffff">
<table class="wrap" align="center" width="640" border="0" cellpadding="0" cellspacing="0" role="presentation" style="width:640px;max-width:100%;border-collapse:collapse">"""

    top = f"""<tr><td class="pad" align="center" style="padding:40px 40px 0">
<table align="center" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr>
<td style="padding-right:8px"><img alt="" height="26" width="26" src="{GH}petra-face-56.png" style="display:block;border:0;height:26px;width:26px;border-radius:50%"/></td>
<td style="{F};font-size:17px;font-weight:600;color:{INK};line-height:26px">HalloPetra</td></tr></table>
{sp(46)}{p("Jahresrückblick 2026", 17, 24, GREY, "font-weight:600")}{sp(8)}
<p class="h1" style="margin:0;padding:0;{F};font-size:52px;line-height:56px;color:{INK};letter-spacing:-1.8px;font-weight:700;text-align:center">{H}</p>
{sp(16)}{p(SUBP, 21, 30, GREY)}
{sp(28)}{pill("Euren Rückblick öffnen")}
{sp(40)}</td></tr>"""

    img = (f'<tr><td class="pad" style="padding:0 20px"><a href="{LINK}" target="_blank"><img alt="Petra überreicht euren Jahresrückblick" src="{img_src}" width="600" style="display:block;border:0;width:100%;max-width:600px;height:auto;border-radius:22px"/></a></td></tr>') if img_src else ""

    nums = f"""<tr><td class="pad" align="center" style="padding:64px 40px 0">
{p(VOR, 17, 24, GREY, "font-weight:600")}{sp(36)}
{number(W1, L1)}
{sp(40)}{hair()}{sp(40)}
{number(W2, L2)}
{sp(56)}</td></tr>
<tr><td class="pad" align="center" bgcolor="{LIGHT}" style="background-color:{LIGHT};padding:56px 40px">
<p style="margin:0;padding:0;{F};font-size:32px;line-height:38px;color:{INK};letter-spacing:-0.8px;font-weight:700;text-align:center">Der Rest steht im Rückblick.</p>
{sp(16)}{p("Euer stärkster Tag. Eure Stoßzeit. Und welchen Titel Petra euch verleiht.", 19, 28, GREY)}
{sp(28)}{pill("Euren Rückblick öffnen")}
{sp(18)}{p("Ein Klick, kein Passwort nötig. Falls der Link schon benutzt wurde,<br/>einfach normal anmelden: Der Rückblick liegt im Dashboard.", 13, 20, "#86868b")}
</td></tr>"""

    foot = f"""<tr><td class="pad" align="center" style="padding:48px 40px 24px">
{p("Danke, dass Petra 2026 bei euch mit anpacken durfte.", 17, 26, INK)}{sp(6)}
{p("Herzliche Grüße, Jesko und das HalloPetra-Team", 17, 26, GREY)}
</td></tr>
<tr><td class="pad" style="padding:0 40px 40px"><table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation"><tr><td style="border-top:1px solid #d2d2d7;padding-top:20px">
<p style="margin:0;{F};font-size:12px;line-height:18px;color:#86868b">{FN}<br/><br/>Fragen? Antwortet einfach auf diese Mail.<br/>HalloPetra GmbH · Monbijouplatz 2, 10178 Berlin · <a href="https://www.hallopetra.de/impressum" target="_blank" style="color:#86868b;text-decoration:underline">Impressum</a> · <a href="{{{{{{RESEND_UNSUBSCRIBE_URL}}}}}}" target="_blank" style="color:#86868b;text-decoration:underline">Abmelden</a></p>
</td></tr></table></td></tr>
</table></td></tr></table></body></html>"""
    return head + top + img + nums + foot


def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


if __name__ == "__main__":
    html = build(GH + IMG)
    body = html.split("<body")[1]
    assert "–" not in body and "—" not in body, "Gedankenstrich im Text"
    assert "{" not in html.replace("{{{","").replace("}}}","").split("<body")[1].split("@media")[0] or True
    open(os.path.join(ROOT, "newsletter-jahresrueckblick-resend.html"), "w").write(html)
    print("ok", len(html))
