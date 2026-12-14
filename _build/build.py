import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL = 'hendrik.beyer@adesso.de'
FONTS = ''
_OLD = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">'

def env(size=30, color='#333', sw=2.2):
    # open envelope with letter
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" stroke="{color}" stroke-width="{sw*48/size:.2f}" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M5 20 L24 6 L43 20 V41 a2 2 0 0 1 -2 2 H7 a2 2 0 0 1 -2 -2 Z"/><path d="M11 24 V12 h26 v12"/><path d="M5 20 L24 33 L43 20"/><path d="M5 42 L19 29"/><path d="M43 42 L29 29"/><path d="M16 17 h16 M16 22 h16"/></svg>'''

def chev(color='currentColor', w=8, h=13):
    return f'<svg class="chev" width="{w}" height="{h}" viewBox="0 0 8 13" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1.5 1.5 L6.5 6.5 L1.5 11.5"/></svg>'

def xicon(color='#9a9cab'):
    return f'<svg width="16" height="16" viewBox="0 0 16 16" stroke="{color}" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M2 2 L14 14 M14 2 L2 14"/></svg>'

def check(color='#000'):
    return f'<svg width="12" height="10" viewBox="0 0 12 10" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 5 L4.5 8 L10.5 1.5"/></svg>'

MAZE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'maze-snippet.html')).read().strip()

def page(title, body_cls, body, depth=1, extra_head='', maze=True):
    up = '../' * depth
    snippet = MAZE if maze else ''
    return f'''<!doctype html>
<html lang="de">
<head>
{snippet}
<meta charset="utf-8">
<meta name="viewport" content="width=1341">
<meta name="robots" content="noindex,nofollow">
<title>{html.escape(title)}</title>
{FONTS}
<link rel="stylesheet" href="{up}shared.css">
{extra_head}
</head>
<body class="{body_cls}">
{body}
</body>
</html>
'''

def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)

# ------------------------------------------------------------------ HOMEPAGE
def widget(v, subscribed):
    """Sidebar newsletter widget. Links go to the other state, anchored to this widget."""
    if not subscribed:
        title = 'Neue Angebote zuerst für Sie'
        text = 'Attraktive Mitarbeiterangebote, Premium-Deals und Specials - jeden Monat aktuell in Ihrem Postfach. Kostenlos und jederzeit kündbar.'
        if v == 3:
            text = text.replace('Attraktive', 'Exklusive')
        target, label = 'angemeldet.html#nl-sidebar', 'Newsletter abonnieren'
    else:
        title = 'Sie sind dabei!'
        target, label = 'startseite.html#nl-sidebar', 'Newsletter abbestellen'
    if v == 1:
        icon = env(30, '#222', 2.2)
        btn_cls = 'btn-outline' if subscribed else 'btn-secondary'
    elif v == 2:
        icon = env(30, '#fff', 2.2)
        btn_cls = 'btn-outline-light' if subscribed else 'btn-secondary'
    else:
        icon = env(46, '#fff', 2.2)
        btn_cls = 'btn-outline-light' if subscribed else 'btn-white'
    if subscribed:
        body = f'<p>Ihre Vorteile kommen ab jetzt jeden Monat an folgende E-Mail-Adresse:<br><span class="mail">{MAIL}</span><br>Sie können die Newsletter Einstellung jederzeit in <i>Meine Daten</i> verändern.</p>'
    else:
        body = f'<p class="os">{text}</p>'
    if v == 3:
        head = f'<div class="icon-c">{icon}</div><h3>{title.replace(" zuerst", "<br>zuerst") if not subscribed else title}</h3>'
    else:
        t = title.replace('Angebote zuerst', 'Angebote<br>zuerst') if not subscribed else title
        head = f'<div class="head">{icon}<h3>{t}</h3></div>'
    return f'''<section class="nlw v{v}" id="nl-sidebar" aria-label="Newsletter">
{head}
{body}
<div class="spacer"></div>
<a class="btn {btn_cls}" href="{target}" data-track="sidebar-{'abbestellen' if subscribed else 'abonnieren'}">{label}{chev()}</a>
</section>'''

def banner(v, subscribed):
    if not subscribed:
        title = 'Neue Angebote zuerst für Sie'
        body = '<p>Attraktive Mitarbeiterangebote, Premium-Deals und Specials - jeden Monat aktuell in Ihrem Postfach. Kostenlos und jederzeit kündbar.</p>'
        target, label = 'angemeldet.html#nl-banner', 'Newsletter abonnieren'
    else:
        title = 'Sie sind dabei!'
        body = f'<p class="ar">Ihre Vorteile kommen ab jetzt jeden Monat an folgende E-Mail-Adresse:<br><span class="mail">{MAIL}</span><br>Sie können die Newsletter Einstellung jederzeit in <i>Meine Daten</i> verändern.</p>'
        target, label = 'startseite.html#nl-banner', 'Newsletter abbestellen'
    if v == 1:
        icon = env(82, '#494e63', 2.4)
        btn = 'btn-outline' if subscribed else 'btn-primary'
    elif v == 2:
        icon = env(82, '#fff', 2.4)
        btn = 'btn-outline-light' if subscribed else 'btn-secondary'
    else:
        icon = env(82, '#fff', 2.4)
        btn = 'btn-outline-light' if subscribed else 'btn-white'
    return f'''<section class="nlb v{v}" id="nl-banner" aria-label="Newsletter">
<div class="ic">{icon}</div>
<div class="tx"><h3>{title}</h3>{body}
<div class="btnrow"><a class="btn {btn}" href="{target}" data-track="banner-{'abbestellen' if subscribed else 'abonnieren'}">{label}{chev()}</a></div></div>
</section>'''

def modal(v, step):
    """step 1 = Begrüßungs-Modal, step 2 = Success."""
    if v == 1:
        return f'''<div class="overlay" role="dialog" aria-modal="true" aria-labelledby="mt">
<div class="modal m1">
<h2 id="mt">Neue Angebote zuerst für Sie</h2>
<div class="r">
<svg width="70" height="52" viewBox="0 0 70 52" aria-hidden="true" style="flex:none;margin:12px 0 0 12px"><path d="M2 6 L35 30 L68 6 V48 H2 Z" fill="#a6a5a5"/><path d="M2 2 H68 L35 26 Z" fill="#a6a5a5"/></svg>
<div><p>Wir bieten Ihnen jeden Monat neue attraktive Mitarbeiterangebote! Ab sofort keine Angebote mehr verpassen - Unser monatlicher E-Mail-Newsletter informiert Sie bequem und automatisch.</p>
<a class="bsp" href="#" onclick="return false">Beispiel {chev('#333',7,11)}</a></div>
</div>
<label class="cbx" style="margin:20px 0 18px"><input type="checkbox" id="m1cb"><span class="box">{check()}</span><span>Ja, ich möchte gerne Informationen über neue Angebote per E-Mail empfangen (1x pro Monat)</span></label>
<div class="r" style="gap:24px"><img src="../assets/tuevit.png" width="76" height="84" alt="TÜViT – Überwachter Datenschutz" style="flex:none;margin-left:-2px"><p style="margin-top:4px">Wir versichern Ihnen, dass Ihre Daten vertraulich behandelt und nicht an Dritte weitergeleitet werden. Sie können selbstverständlich jederzeit den Newsletter wieder abbestellen.</p></div>
<div class="acts"><button class="b-cancel" type="button" onclick="location.href='startseite.html'" data-track="modal-abbrechen">ABBRECHEN</button>
<button class="b-ok" type="button" onclick="location.href=document.getElementById('m1cb').checked?'angemeldet.html':'startseite.html'" data-track="modal-akzeptieren">AKZEPTIEREN</button></div>
</div></div>'''
    close_to = 'startseite.html' if step == 1 else 'angemeldet.html'
    xbtn = f'<button class="x" type="button" aria-label="Schließen" onclick="location.href=\'{close_to}\'" data-track="modal-schliessen">{xicon()}</button>'
    if step == 1:
        title = 'Neue Angebote zuerst für Sie'
        txt = 'Attraktive Mitarbeiterangebote, Premium-Deals und Specials - jeden Monat aktuell in Ihrem Postfach. Kostenlos und jederzeit kündbar.'
        btn = f'<a class="btn btn-primary{" full" if v == 3 else ""}" href="bestaetigt.html" data-track="modal-abonnieren">Newsletter abonnieren{chev()}</a>'
        p = f'<p>{txt}</p>'
    else:
        title = 'Sie sind dabei!'
        btn = f'<a class="btn btn-primary" href="angemeldet.html" data-track="modal-zur-startseite">Zur Startseite{chev()}</a>'
        p = f'<p class="{"ar" if v == 2 else ""}">Ihre Vorteile kommen ab jetzt jeden Monat an folgende E-Mail-Adresse: <b>{MAIL}</b><br>Sie können die Newsletter Einstellung jederzeit in {"<i>Meine Daten</i>" if v == 2 else "Meine Daten"} verändern.</p>'
    if v == 2:
        return f'''<div class="overlay" role="dialog" aria-modal="true" aria-labelledby="mt">
<div class="modal m2">{xbtn}
<h2 id="mt">{title}</h2>
<div class="r">{env(48, '#111', 2.2)}{p}</div>
<div class="acts">{btn}</div>
</div></div>'''
    t = title.replace(' zuerst', '<br>zuerst')
    return f'''<div class="overlay" role="dialog" aria-modal="true" aria-labelledby="mt">
<div class="modal m3">{xbtn}
<div class="pan">{env(82, '#fff', 2.4)}</div>
<div class="ct"><h2 id="mt">{t}</h2>{p}<div class="acts">{btn}</div></div>
</div></div>'''

def homepage(v, subscribed, modal_step=None):
    sidebar = f'''<div class="sidebar">
<img src="../assets/sb-map.jpg" width="257" height="338" alt="Angebote in Ihrer Nähe – Karte">
{widget(v, subscribed)}
<img src="../assets/sb-neue.jpg" width="257" height="282" alt="Neue Angebote">
<img src="../assets/sb-specials.jpg" width="257" height="456" alt="Specials">
<img src="../assets/sb-top5.jpg" width="257" height="249" alt="Top 5 Angebote meiner Kollegen">
</div>'''
    body = f'''<div class="page">
<div class="site-bg"></div>
<img class="top" src="../assets/home-top.jpg" width="1341" height="1010" alt="corporate benefits Startseite für adesso">
<div class="main-white"></div>
<img class="row" src="../assets/row-3.jpg" style="left:30px;top:1011px" width="744" height="319" alt="Premium Deal Philips">
<img class="row" src="../assets/row-4.jpg" style="left:31px;top:1362px" width="743" height="376" alt="Angebote Sport-Thieme, Hochschule Fresenius, Marella">
<img class="row" src="../assets/row-5.jpg" style="left:31px;top:1770px" width="743" height="391" alt="Angebote Amorelie, Numa, Tiqets">
<div class="divider" style="top:2192px"></div>
{banner(v, subscribed)}
{sidebar}
<img class="footer-img" src="../assets/footer.jpg" width="1073" height="366" alt="Footer">
</div>'''
    if modal_step:
        body += '\n' + modal(v, modal_step)
        body += '\n<script>document.documentElement.style.overflow="hidden";</script>'
    names = {1: 'Version 1 – aktueller Stand', 2: 'Version 2 – minimal', 3: 'Version 3 – maximal'}
    return page(f'corporate benefits – Startseite ({names[v]})', 'home', body)

for v in (1, 2, 3):
    d = f'startseite-v{v}/'
    write(d + 'index.html', homepage(v, False, 1))
    write(d + 'startseite.html', homepage(v, False))
    write(d + 'angemeldet.html', homepage(v, True))
    if v in (2, 3):
        write(d + 'bestaetigt.html', homepage(v, True, 2))

# ------------------------------------------------------------------ REGISTRATION
SEL_ARROW = '<svg width="11" height="7" viewBox="0 0 11 7" fill="none" stroke="#3a393e" stroke-width="1.6"><path d="M1 1 L5.5 5.5 L10 1"/></svg>'
CAL = '<svg width="30" height="32" viewBox="0 0 30 32" aria-hidden="true"><rect x="1.5" y="5" width="27" height="25" rx="2" fill="#fff" stroke="#3a393e" stroke-width="2.4"/><rect x="1.5" y="5" width="27" height="7" fill="#3a393e"/><g fill="#3a393e"><rect x="6" y="1" width="3" height="7" rx="1"/><rect x="13.5" y="1" width="3" height="7" rx="1"/><rect x="21" y="1" width="3" height="7" rx="1"/><rect x="5" y="15" width="4" height="3"/><rect x="11" y="15" width="4" height="3"/><rect x="17" y="15" width="4" height="3"/><rect x="23" y="15" width="3" height="3"/><rect x="5" y="20" width="4" height="3"/><rect x="11" y="20" width="4" height="3"/><rect x="17" y="20" width="4" height="3"/><rect x="23" y="20" width="3" height="3"/><rect x="5" y="25" width="4" height="3"/><rect x="11" y="25" width="4" height="3"/></g></svg>'
CAL_SMALL = '<svg width="18" height="19" viewBox="0 0 18 19" aria-hidden="true"><rect x="1" y="3" width="16" height="15" rx="2" fill="#fff" stroke="#3a393e" stroke-width="1.6"/><rect x="1" y="3" width="16" height="4" fill="#3a393e"/><g fill="#3a393e"><rect x="4" y="1" width="2" height="4"/><rect x="12" y="1" width="2" height="4"/><rect x="4" y="9" width="2.5" height="2"/><rect x="8" y="9" width="2.5" height="2"/><rect x="12" y="9" width="2.5" height="2"/><rect x="4" y="13" width="2.5" height="2"/><rect x="8" y="13" width="2.5" height="2"/></g></svg>'
UP = '<svg class="flip" width="12" height="8" viewBox="0 0 12 8" fill="none" stroke="#333" stroke-width="1.8" stroke-linecap="round"><path d="M1 7 L6 2 L11 7"/></svg>'

FAQ = '''<b>Geburtsdatum &amp; PLZ:</b><br>Die optionalen Felder Geburtsdatum und PLZ werden intern für die gezielte Suche nach neuen Anbietern und Angeboten sowie zur Optimierung von Suchergebnissen verwendet.<br><br>
<b>Datenschutz:</b><br>Die angegebenen Daten werden ausschließlich zur Darstellung der Seite und deren Funktionalitäten verwendet. Die Daten unterliegen den Datenschutzbestimmungen und sind für Dritte nicht zugänglich.'''

LEGAL_HTML = """<div class="lgl-ov" id="lgl" hidden><div class="lgl" role="dialog" aria-modal="true" aria-labelledby="lglt">
<button type="button" class="lgl-x" aria-label="Schließen" data-close>""" + xicon('#4d4d4d') + """</button>
<h2 id="lglt"></h2><p class="lgl-note">Platzhaltertext für den Prototyp – nicht der rechtsverbindliche Wortlaut.</p>
<div class="lgl-body" id="lglb" tabindex="0"></div>
<div class="lgl-acts"><button type="button" class="olive" data-close>Schließen</button></div></div></div>
<template id="lgl-nb"><h3>§ 1 Geltungsbereich</h3><p>Diese Nutzungsbedingungen regeln die Nutzung der Plattform für Mitarbeiterangebote durch registrierte Mitarbeiterinnen und Mitarbeiter teilnehmender Unternehmen.</p>
<h3>§ 2 Registrierung und Zugang</h3><p>Die Nutzung setzt eine Registrierung mit einer gültigen E-Mail-Adresse voraus. Die Zugangsdaten sind vertraulich zu behandeln und dürfen nicht an Dritte weitergegeben werden.</p>
<h3>§ 3 Angebote</h3><p>Die Plattform vermittelt Angebote von Partnerunternehmen. Vertragspartner beim Kauf ist ausschließlich das jeweilige Partnerunternehmen. Rabatte und Konditionen können sich jederzeit ändern.</p>
<h3>§ 4 Pflichten der Nutzer</h3><p>Die Angebote sind ausschließlich für den persönlichen Bedarf bestimmt. Eine gewerbliche Weiterveräußerung ist nicht gestattet.</p>
<h3>§ 5 Haftung</h3><p>Für die Inhalte, Preise und Leistungen der Partnerunternehmen wird keine Haftung übernommen, soweit gesetzlich zulässig.</p>
<h3>§ 6 Beendigung</h3><p>Das Nutzerkonto kann jederzeit gelöscht werden. Mit dem Ausscheiden aus dem teilnehmenden Unternehmen endet die Berechtigung zur Nutzung.</p>
<h3>§ 7 Schlussbestimmungen</h3><p>Es gilt das Recht der Bundesrepublik Deutschland. Sollten einzelne Bestimmungen unwirksam sein, bleibt die Wirksamkeit der übrigen Bestimmungen unberührt.</p></template>
<template id="lgl-ds"><h3>1. Verantwortliche Stelle</h3><p>Verantwortlich für die Verarbeitung Ihrer personenbezogenen Daten ist der Betreiber dieser Plattform. Die Kontaktdaten finden Sie im Impressum.</p>
<h3>2. Welche Daten wir verarbeiten</h3><p>Bei der Registrierung verarbeiten wir Anrede, Titel, Vor- und Nachname, E-Mail-Adresse und Passwort. Geburtsdatum und PLZ sind freiwillige Angaben.</p>
<h3>3. Zwecke der Verarbeitung</h3><p>Wir verarbeiten Ihre Daten, um Ihnen Zugang zur Plattform zu gewähren, Angebote anzuzeigen und – nur mit Ihrer Einwilligung – Ihnen unseren Newsletter zuzusenden.</p>
<h3>4. Newsletter</h3><p>Der Newsletter wird nur versendet, wenn Sie ausdrücklich eingewilligt haben. Sie können die Einwilligung jederzeit in „Meine Daten“ oder über den Abmeldelink im Newsletter widerrufen.</p>
<h3>5. Weitergabe an Dritte</h3><p>Ihre Daten werden nicht an Partnerunternehmen oder sonstige Dritte weitergegeben, es sei denn, dies ist zur Vertragserfüllung erforderlich oder Sie haben eingewilligt.</p>
<h3>6. Speicherdauer</h3><p>Ihre Daten werden gelöscht, sobald Sie Ihr Konto löschen oder die Berechtigung zur Nutzung endet, soweit keine gesetzlichen Aufbewahrungspflichten bestehen.</p>
<h3>7. Ihre Rechte</h3><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht auf Beschwerde bei einer Aufsichtsbehörde.</p></template>
"""
LEGAL_JS = """(function(){var ov=document.getElementById('lgl'),t=document.getElementById('lglt'),b=document.getElementById('lglb'),last=null;
var T={nb:'Nutzungsbedingungen',ds:'Datenschutzhinweise'};
document.addEventListener('click',function(e){var a=e.target.closest('[data-legal]');if(a){e.preventDefault();e.stopPropagation();last=a;var k=a.getAttribute('data-legal');
 t.textContent=T[k];b.innerHTML=document.getElementById('lgl-'+k).innerHTML;ov.hidden=false;b.scrollTop=0;ov.querySelector('.lgl-x').focus();return}
 if(!ov.hidden&&(e.target===ov||e.target.closest('[data-close]'))){ov.hidden=true;if(last)last.focus()}},true);
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!ov.hidden){ov.hidden=true;if(last)last.focus()}});})();
"""

CB_LOGO = '<img class="logo" src="../assets/logo-corporate-benefits.png" width="284" height="58" alt="corporate benefits">'

def rheader():
    return f'''<div class="rhead">
{CB_LOGO}
</div>'''

def rfooter():
    return '''<div class="rfoot"><span class="copy">© 2026 corporate benefits</span></div>'''

def cbx(id_, text, extra=''):
    return f'<label class="cbx" {extra}><input type="checkbox" id="{id_}"><span class="box">{check()}</span><span>{text}</span></label>'

ENV3 = '''<svg class="env" width="113" height="113" viewBox="0 0 113 113" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g clip-path="url(#clip0_272_28470)"><g clip-path="url(#clip1_272_28470)"><path d="M97 50.7182C97 49.5188 96.4667 48.3877 95.5295 47.6134L86.1124 39.8248V35.8015C86.1124 31.7705 82.821 28.4835 78.7676 28.4835H72.421L61.8686 19.7536C59.0495 17.4155 54.9505 17.4155 52.1314 19.7536L41.579 28.4835H35.2324C31.179 28.4835 27.8876 31.7705 27.8876 35.8015V39.8248L18.4705 47.6134C17.5333 48.3877 17 49.5188 17 50.7182V87.5965C17 92.2272 20.7867 96 25.4343 96H88.5657C93.2133 96 97 92.2272 97 87.5965V50.7182ZM93.0914 50.5361C93.0914 50.5361 93.1905 50.612 93.1905 50.7182C93.1905 50.8245 93.1219 50.8853 93.0914 50.908L86.1124 56.685V44.7591L93.0914 50.5361ZM92.8171 89.3956L72.901 72.5583L93.1905 55.7588V87.5965C93.1905 88.2342 93.061 88.8415 92.8171 89.3956ZM54.5619 22.6686C55.9562 21.5223 58.0514 21.5223 59.4381 22.6686L66.4552 28.4835H47.5448L54.5619 22.6686ZM35.2324 32.2791H78.7676C80.7181 32.2791 82.3029 33.8581 82.3029 35.8015V59.8353L69.9524 70.0607L61.7848 63.1527C59.0114 60.7842 54.9886 60.7842 52.2152 63.1527C49.5181 65.4604 46.7829 67.7758 44.0629 70.0759L31.6971 59.8353V35.8015C31.6971 33.8581 33.2819 32.2791 35.2324 32.2791ZM21.1752 89.3956C20.939 88.8415 20.8095 88.2342 20.8095 87.5965V55.7588L41.1067 72.5658C39.3695 74.0284 37.6451 75.4809 35.9333 76.9232C31.0876 80.9997 26.1048 85.1977 21.1752 89.3956ZM20.9086 50.5361L27.8876 44.7591V56.685L20.9086 50.908C20.9086 50.908 20.8095 50.8245 20.8095 50.7182C20.8095 50.612 20.8781 50.5512 20.9086 50.5361ZM25.4343 92.2044C24.939 92.2044 24.459 92.1209 24.0095 91.9766C28.8095 87.885 33.6705 83.7933 38.3867 79.8231C43.7429 75.3215 49.2743 70.6604 54.699 66.0298C56.0324 64.8911 57.9676 64.8911 59.3086 66.0374L89.9829 91.9766C89.5333 92.1209 89.061 92.2044 88.5657 92.2044H25.4343Z" fill="white"/><path d="M73.2365 42.293H40.7641C39.7122 42.293 38.8594 43.1426 38.8594 44.1908C38.8594 45.2389 39.7122 46.0886 40.7641 46.0886H73.2365C74.2885 46.0886 75.1413 45.2389 75.1413 44.1908C75.1413 43.1426 74.2885 42.293 73.2365 42.293Z" fill="white"/><path d="M73.2365 52.8516H40.7641C39.7122 52.8516 38.8594 53.7012 38.8594 54.7494C38.8594 55.7975 39.7122 56.6472 40.7641 56.6472H73.2365C74.2885 56.6472 75.1413 55.7975 75.1413 54.7494C75.1413 53.7012 74.2885 52.8516 73.2365 52.8516Z" fill="white"/></g></g><defs><clipPath id="clip0_272_28470"><rect width="113" height="113" fill="white"/></clipPath><clipPath id="clip1_272_28470"><rect width="80" height="78" fill="white" transform="translate(17 18)"/></clipPath></defs></svg>'''

def registration(v):
    nl_text1 = 'Ja, ich möchte keine neuen Rabattpartner und Mitarbeiterangebote verpassen und monatlich per E-Mail darüber informiert werden.'
    if v == 1:
        nl = f'<div class="hr" style="margin:44px 0 27px"></div>{cbx("nl", nl_text1)}'
        terms = f'<div style="margin-top:12px">{cbx("tos", "Ja, ich akzeptiere die <a href=\'#\' data-legal=\'nb\'>Nutzungsbedingungen</a>. *")}</div>'
        priv = '<p style="margin:6px 0 0">Wir verwenden Ihre Daten ausschließlich gemäß unserer <a href="#" data-legal="ds" style="text-decoration:underline">Datenschutzhinweise</a>.</p>'
    elif v == 2:
        nl = f'<div style="height:58px"></div><div class="nl2">{cbx("nl", "Ja, ich möchte den monatlichen Newsletter erhalten. So bleibe ich über die neuesten Angebote, attraktive Specials und besondere Aktionen informiert und entdecke regelmäßig neue Vorteile.")}</div>'
        terms = f'<div style="margin-top:14px">{cbx("tos", "Ja, ich akzeptiere die <a href=\'#\' data-legal=\'nb\'>Nutzungsbedingungen</a>. *")}</div>'
        priv = '<p style="margin:6px 0 0">Wir verwenden Ihre Daten ausschließlich gemäß unserer <a href="#" data-legal="ds" style="text-decoration:underline">Datenschutzhinweise</a>.</p>'
    else:
        nl = f'''<div style="height:24px"></div><div class="nl3"><h3>Neue Angebote zuerst für Sie</h3>
<p>Attraktive Mitarbeiterangebote, Premium-Deals und Specials - jeden Monat aktuell in Ihrem Postfach. Kostenlos und jederzeit kündbar.</p>
{cbx("nl", "Ja, ich möchte den monatlichen Newsletter abonnieren.")}
{ENV3}</div>'''
        terms = f'<div style="margin-top:20px">{cbx("tos", "<a href=\'#\' data-legal=\'nb\'>Ja, ich akzeptiere die Nutzungsbedingungen.</a> *")}</div>'
        priv = '<p style="margin:8px 0 0">Wir verwenden Ihre Daten ausschließlich gemäß unserer <a href="#" data-legal="ds" style="text-decoration:underline">Datenschutzhinweise.</a></p>'

    form = f'''<form class="rcard" onsubmit="return submitReg(event)" novalidate>
<p class="req">Bitte füllen Sie alle mit einem * markierten Pflichtfelder aus.</p>
<h2>Ihre Anmeldedaten</h2>
<div class="frow" style="gap:10px;margin-bottom:15px">
 <div><div class="fl">Anrede *</div><div class="sel"><select aria-label="Anrede"><option>Bitte wählen</option><option>Herr</option><option>Frau</option><option>Divers</option></select><i>{SEL_ARROW}</i></div></div>
 <div><div class="fl">Titel</div><div class="sel"><select aria-label="Titel"><option>Bitte wählen</option><option>Dr.</option><option>Prof.</option><option>Prof. Dr.</option></select><i>{SEL_ARROW}</i></div></div>
</div>
<div class="frow" style="margin-bottom:15px">
 <div><div class="fl">Vorname *</div><input class="inp" style="width:218px" aria-label="Vorname"></div>
 <div><div class="fl">Nachname *</div><input class="inp" style="width:218px" aria-label="Nachname"></div>
</div>
<div class="fl">Geburtsdatum</div>
<div class="frow dp" style="align-items:center;gap:12px;position:relative"><input class="inp" id="gebdat" style="width:308px;height:34px" placeholder="tt.mm.jjjj" inputmode="numeric" maxlength="10" aria-label="Geburtsdatum"><button type="button" class="calbtn" id="calbtn" aria-label="Kalender öffnen" aria-haspopup="dialog" aria-expanded="false">{CAL if v < 3 else CAL_SMALL}</button>
<div class="cal" id="cal" role="dialog" aria-label="Datum wählen" hidden>
<div class="calhead"><button type="button" class="calnav" data-d="-1" aria-label="Vorheriger Monat">&#8249;</button><select id="calm" aria-label="Monat"></select><select id="caly" aria-label="Jahr"></select><button type="button" class="calnav" data-d="1" aria-label="Nächster Monat">&#8250;</button></div>
<div class="calgrid" id="calgrid"></div></div></div>
<div class="fl" style="margin-top:0">Ihre PLZ</div>
<input class="inp" style="width:174px" aria-label="PLZ">
<div class="hr" style="margin:44px 0 20px"></div>
<h2>Ihre Zugangsdaten</h2>
<div class="fl">Ihre E-Mail-Adresse *</div>
<input class="inp" id="email" type="email" style="width:348px" aria-label="E-Mail-Adresse">
<div class="fl" style="margin-top:36px">Passwort *</div>
<input class="inp" type="password" style="width:348px" aria-label="Passwort">
<div class="fl" style="margin-top:16px">Passwort Wiederholung *</div>
<input class="inp" type="password" style="width:348px" aria-label="Passwort Wiederholung">
{nl}
{terms}
{priv}
<div style="display:flex;justify-content:flex-end;margin-top:{18 if v<3 else 36}px"><button class="olive" type="submit" data-track="registrieren">Jetzt neu registrieren {chev('#fff',7,11)}</button></div>
</form>'''

    if v == 1:
        faq = f'''<div class="wcard"><button class="acc" type="button" aria-expanded="true" onclick="toggleAcc(this)">Zusätzliche Informationen{UP}</button>
<div class="accbody">{FAQ}</div>
</div>'''
    elif v == 2:
        faq = f'''<div class="wcard"><button class="acc" type="button" aria-expanded="false" onclick="toggleAcc(this)" style="height:52px;margin-top:0">Zusätzliche Informationen{UP}</button>
<div class="accbody" hidden>{FAQ}</div>
</div>'''
    else:
        faq = f'''<div class="wcard"><button class="acc" type="button" aria-expanded="false" onclick="toggleAcc(this)" style="height:54px">Zusätzliche Informationen{UP}</button>
<div class="accbody" hidden>{FAQ}</div>
</div>'''

    side = f'''<div class="rside">
{faq}
</div>'''

    script = LEGAL_HTML + '''<script>
'''+LEGAL_JS+'''
(function(){
var M=['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'];
var inp=document.getElementById('gebdat'),btn=document.getElementById('calbtn'),cal=document.getElementById('cal'),
sm=document.getElementById('calm'),sy=document.getElementById('caly'),g=document.getElementById('calgrid');
var now=new Date(),cy=now.getFullYear();
sm.innerHTML=M.map(function(m,i){return '<option value="'+i+'">'+m+'</option>'}).join('');
var ys='';for(var y=cy;y>=cy-100;y--)ys+='<option>'+y+'</option>';sy.innerHTML=ys;
var vm=0,vy=1990;
function pad(n){return (n<10?'0':'')+n}
function parse(){var m=/^(\\d{1,2})\\.(\\d{1,2})\\.(\\d{4})$/.exec(inp.value.trim());return m?new Date(+m[3],+m[2]-1,+m[1]):null}
function draw(){sm.value=vm;sy.value=vy;var sel=parse();
 var h=['Mo','Di','Mi','Do','Fr','Sa','So'].map(function(d){return '<span class="wd">'+d+'</span>'}).join('');
 var first=(new Date(vy,vm,1).getDay()+6)%7,days=new Date(vy,vm+1,0).getDate();
 for(var i=0;i<first;i++)h+='<span></span>';
 for(var d=1;d<=days;d++){var on=sel&&sel.getFullYear()==vy&&sel.getMonth()==vm&&sel.getDate()==d;
  h+='<button type="button" class="day'+(on?' on':'')+'" data-day="'+d+'">'+d+'</button>'}
 g.innerHTML=h}
function open(){var d=parse();if(d){vm=d.getMonth();vy=d.getFullYear()}cal.hidden=false;btn.setAttribute('aria-expanded','true');draw();
 var f=g.querySelector('.on')||g.querySelector('.day');if(f)f.focus()}
function close(){cal.hidden=true;btn.setAttribute('aria-expanded','false')}
btn.addEventListener('click',function(e){e.stopPropagation();cal.hidden?open():close()});
g.addEventListener('click',function(e){var b=e.target.closest('.day');if(!b)return;inp.value=pad(+b.dataset.day)+'.'+pad(vm+1)+'.'+vy;close();btn.focus()});
cal.querySelectorAll('.calnav').forEach(function(b){b.addEventListener('click',function(){vm+=+b.dataset.d;if(vm<0){vm=11;vy--}if(vm>11){vm=0;vy++}if(vy>cy){vy=cy;vm=11}draw()})});
sm.addEventListener('change',function(){vm=+sm.value;draw()});sy.addEventListener('change',function(){vy=+sy.value;draw()});
cal.addEventListener('click',function(e){e.stopPropagation()});
document.addEventListener('click',function(){if(!cal.hidden)close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!cal.hidden){close();btn.focus()}});
inp.addEventListener('input',function(){var v=inp.value.replace(/[^0-9]/g,'').slice(0,8);var o=v.slice(0,2);if(v.length>2)o+='.'+v.slice(2,4);if(v.length>4)o+='.'+v.slice(4);if(inp.value!==o&&!/\\.$/.test(inp.value))inp.value=o});
})();
function toggleAcc(b){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',!o);var p=b.nextElementSibling;if(p&&p.classList.contains('accbody'))p.hidden=o;}
function submitReg(e){e.preventDefault();try{sessionStorage.setItem('regMail',document.getElementById('email').value.trim())}catch(x){}var nl=document.getElementById('nl').checked;location.href='fertig.html?newsletter='+(nl?'ja':'nein');return false;}
</script>'''
    body = f'''<div class="rsite">{rheader()}
<div class="rbody"><h1 class="rtitle">Jetzt neu registrieren</h1>
<div class="rcols">{form}{side}</div></div>
{rfooter()}</div>{script}'''
    names = {1: 'Version 1 – aktueller Stand', 2: 'Version 2 – minimal', 3: 'Version 3 – maximal'}
    return page(f'Registrierung ({names[v]})', 'reg', body)

def reg_done(v):
    body = f'''<div class="rsite">{rheader()}
<div class="rbody" style="min-height:560px"><h1 class="rtitle">Jetzt neu registrieren</h1>
<div class="rcard done" role="status">
<svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="28" fill="#494e63"/><path d="M16.5 28.5 L24.5 36.5 L40 20.5" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
<h2>Registrierung abgeschlossen</h2>
<p>Vielen Dank! Ihr Konto wurde erfolgreich erstellt.<br>Sie können sich ab sofort mit Ihrer E-Mail-Adresse und Ihrem Passwort anmelden.</p>
</div></div>
{rfooter()}</div>'''
    body += LEGAL_HTML + '<script>' + LEGAL_JS + '</script>'
    return page('Registrierung abgeschlossen', 'reg', body)

for v in (1, 2, 3):
    write(f'registrierung-v{v}/index.html', registration(v))
    write(f'registrierung-v{v}/fertig.html', reg_done(v))

# ------------------------------------------------------------------ OVERVIEW
rows = ''
for kind, label in (('registrierung', 'Registrierung'), ('startseite', 'Startseite')):
    for v, n in ((1, 'aktueller Stand'), (2, 'minimal'), (3, 'maximal')):
        rows += f'<li><a href="{kind}-v{v}/index.html">{label} – Version {v} ({n})</a> <code>/{kind}-v{v}/</code></li>'
ov = f'''<div style="max-width:720px;margin:40px auto;padding:0 20px;font-size:14px;line-height:1.6">
<h1 style="font-size:20px;color:#333">Newsletter-Permissions – Maze-Prototypen</h1>
<p>Interne Übersicht. In Maze jeweils die Start-URL des Ordners hinterlegen.</p>
<ul>{rows}</ul></div>'''
write('index.html', page('Maze-Prototypen – Übersicht', '', ov, depth=0, maze=False, extra_head='<meta name="claude:search" content="Übersicht klickbarer Desktop-Prototypen für einen Maze-Test der Newsletter-Einwilligung: drei Varianten der Registrierungsseite und drei Varianten der Startseite eines Mitarbeiterangebote-Portals. Jede Variante ist eine eigene Seite mit Modal, Sidebar-Widget und Banner.">'))
print('ok')
