"""Makes every app's privacy page from its policy.json, so all of them read and look the same.

    python build.py            all apps
    python build.py blessui    one app

Only the standard library. What differs per app is in <app>/policy.json; the sections that are the
same for every app without accounts or servers are in COMMON below and are chosen by name.
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
BASE = "https://btudvc.github.io/privacy/"
LANG = {"tr": "Türkçe", "en": "English"}
MONTHS = {
    "tr": "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split(),
    "en": "January February March April May June July August September October November December".split(),
}
UI = {
    "tr": {"title": "{app} Gizlilik Politikası", "date": "Son güncelleme: {d} {m} {y}", "short": "Kısaca", "out": "Telefonundan ne çıkar, kime gider",
           "perms": "İzinler", "kept": "Telefonunda saklananlar", "contact": "İletişim",
           "contact_p": "Soruların ve isteklerin için: {mail}. Bize yazarsan e-postanı yalnızca sana cevap vermek için kullanırız.", "home": "Uygulamaların gizlilik politikaları"},
    "en": {"title": "{app} Privacy Policy", "date": "Last updated: {d} {m} {y}", "short": "In short", "out": "What leaves your phone, and who gets it",
           "perms": "Permissions", "kept": "What is kept on your phone", "contact": "Contact",
           "contact_p": "For questions and requests: {mail}. If you write to us, we use your email only to answer you.", "home": "Privacy policies of our apps"},
}
# For apps with no account and no server of ours. An app that has one writes its own sections instead.
COMMON = {
    "security": {
        "tr": ("Güvenlik", "{app} interneti yalnızca şifreli bağlantıyla (HTTPS) kullanır. Telefonda saklananlar uygulamanın kendi özel alanında durur; diğer uygulamalar bu alanı okuyamaz."),
        "en": ("Security", "{app} uses the internet only over encrypted connections (HTTPS). What it keeps on the phone is in the app's own private storage, which other apps cannot read.")},
    "deletion": {
        "tr": ("Saklama ve silme", "Bir sunucumuz olmadığı için uygulamadaki verilerin bizde bulunmaz. Telefondakiler, sen değiştirene ya da silene kadar kalır. Telefondakilerin hepsini silmek için uygulamayı kaldır ya da telefonun ayarlarında uygulamanın depolama alanını temizle. Bize e-posta yazdıysan yazışmayı silmemizi isteyebilirsin."),
        "en": ("Data retention and deletion", "We run no servers, so we do not have the data in your app. What is on the phone stays until you change or delete it. To delete everything on the phone, uninstall the app or clear its storage in the phone's settings. If you have emailed us, you can ask us to delete the messages.")},
    "rights": {
        "tr": ("Hakların", "İzinleri istediğin zaman telefonun ayarlarından geri alabilirsin; o izne bağlı özellik durur, uygulamanın geri kalanı çalışır. Kişisel verilerle ilgili yasalardan (KVKK ve GDPR gibi) doğan haklarını kullanmak ya da soru sormak için aşağıdaki adrese yazabilirsin."),
        "en": ("Your rights", "You can take back a permission at any time in the phone's settings; the feature that needs it stops working and the rest of the app keeps working. To use your rights under data protection laws (such as the GDPR and Turkey's KVKK) or to ask a question, write to the address below.")},
    "children": {
        "tr": ("Çocuklar", "{app} çocuklara yönelik değildir ve çocuklardan bilerek kişisel veri toplamaz."),
        "en": ("Children", "{app} is not directed at children and does not knowingly collect personal data from them.")},
    "changes": {
        "tr": ("Değişiklikler", "Uygulamanın verilerle yaptığı bir şey değişirse bu sayfa ve üstündeki tarih güncellenir."),
        "en": ("Changes", "If what the app does with data changes, this page and the date at the top are updated.")},
}


def rich(s):
    """Plain text, with [words](https://address) as a link."""
    return re.sub(r"\[([^\]]+)\]\((https://[^)]+)\)", r'<a href="\2">\1</a>', html.escape(s, quote=False))


def rows(items):
    return "".join(f'<div class="row"><h3>{rich(i["what"])}</h3>' + "".join(f"<p{c}>{rich(i[k])}</p>" for k, c in (("to", ' class="to"'), ("text", "")) if k in i) + "</div>" for i in items)


def part(p, lang):
    app, t, u = p["app"], p[lang], UI[lang]
    y, m, d = (int(x) for x in p["updated"].split("-"))
    mail = f'<a href="mailto:{p["contact"]}">{p["contact"]}</a>'
    o = [f'<header><img src="icon.png" alt=""><div><h1>{u["title"].format(app=app)}</h1>'
         f'<p class="date">{u["date"].format(d=d, m=MONTHS[lang][m - 1], y=y)}</p></div></header>', f'<p class="lead">{rich(t["lead"])}</p>']
    o.append('<div class="short">' + "".join(f"<div><b>{rich(a)}</b><span>{rich(b)}</span></div>" for a, b in t["short"]) + "</div>")
    for key in ("out", "perms", "kept"):
        if t.get(key):
            o.append(f'<h2>{u[key]}</h2><div class="card">{rows(t[key])}</div>')
            if t.get(key + "_note"): o.append(f'<p class="note">{rich(t[key + "_note"])}</p>')
    for s in t.get("more", []):
        o.append(f'<h2>{rich(s["title"])}</h2><div class="card text"><p>{rich(s["text"])}</p></div>')
    for name in p["common"]:
        a, b = COMMON[name][lang]
        o.append(f'<h2>{a}</h2><div class="card text"><p>{b.format(app=app)}</p></div>')
    o.append(f'<h2>{u["contact"]}</h2><div class="card text"><p>{u["contact_p"].format(mail=mail)}</p></div>')
    return "\n".join(o)


# Both languages are in the page, so it reads without scripts too; the script only leaves the reader's own.
SCRIPT = """(function(){var L=['tr','en'],h=location.hash.slice(1),w=L.indexOf(h)>=0?h:((navigator.language||'').slice(0,2)==='tr'?'tr':'en');
function s(w){L.forEach(function(l){document.getElementById(l).hidden=l!==w;var a=document.getElementById('to-'+l);l===w?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});
document.documentElement.lang=w;document.title=document.querySelector('#'+w+' h1').textContent}
s(w);addEventListener('hashchange',function(){var h=location.hash.slice(1);if(L.indexOf(h)>=0){s(h);scrollTo(0,0)}})})()"""


def page(title, body, css, head=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title}</title>
<link rel="stylesheet" href="{css}">{head}
</head>
<body>
{body}
</body>
</html>
"""


def build(slug):
    d = ROOT / slug
    p = json.loads((d / "policy.json").read_text(encoding="utf-8"))
    a, b = p["tr"], p["en"]
    for k in set(a) | set(b):   # the two languages must say the same things
        assert type(a.get(k)) is type(b.get(k)) and (isinstance(a[k], str) or len(a[k]) == len(b[k])), f"{slug}: '{k}' differs between tr and en"
    nav = "<nav><div>" + "".join(f'<a id="to-{l}" href="#{l}" lang="{l}">{n}</a>' for l, n in LANG.items()) + "</div></nav>"
    body = nav + "\n" + "\n".join(f'<main id="{l}" lang="{l}"{" class=other" if l == "en" else ""}>\n{part(p, l)}\n</main>' for l in LANG) + f"\n<script>{SCRIPT}</script>"
    head = f'\n<link rel="icon" href="icon.png">\n<link rel="canonical" href="{BASE}{slug}/">'
    (d / "index.html").write_text(page(f'{p["app"]} Privacy Policy', body, "../style.css", head), encoding="utf-8", newline="\n")
    return p


slugs = sorted(x.parent.name for x in ROOT.glob("*/policy.json") if not x.parent.name.startswith("_"))
for s in slugs:
    if len(sys.argv) < 2 or s in sys.argv[1:]: build(s); print("built", s)
apps = [(s, json.loads((ROOT / s / "policy.json").read_text(encoding="utf-8"))["app"]) for s in slugs]
cards = "".join(f'<div class="row"><h3><a href="{s}/">{html.escape(n)}</a></h3></div>' for s, n in apps)
(ROOT / "index.html").write_text(page("Privacy policies", f'<main><header><div><h1>{UI["en"]["home"]}</h1><p class="date" lang="tr">{UI["tr"]["home"]}</p></div></header><div class="card">{cards}</div></main>', "style.css"), encoding="utf-8", newline="\n")
