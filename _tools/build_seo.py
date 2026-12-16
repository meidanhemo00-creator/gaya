#!/usr/bin/env python3
"""Builds the SEO/GEO landing pages (static HTML, readable without JS) + llms.txt + sitemap.
Run from anywhere: python3 _tools/build_seo.py   (the _tools folder is not served by GitHub Pages)."""
import json, os, urllib.parse, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://gayaclinic.co.il"
PHONE, TEL = "054-2254120", "+972542254120"
ADDR = "יגאל ידין 4, מגדל העמק"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=%D7%99%D7%92%D7%90%D7%9C+%D7%99%D7%93%D7%99%D7%9F+4+%D7%9E%D7%92%D7%93%D7%9C+%D7%94%D7%A2%D7%9E%D7%A7"
NEAR = "הקליניקה נמצאת במגדל העמק, דקות נסיעה מעפולה, נוף הגליל, יקנעם עילית, רמת ישי ונצרת."
TODAY = datetime.date.today().isoformat()
PRICE = "200&nbsp;₪ לטיפול. כרטיסיית 3 טיפולים ב־540&nbsp;₪, וכרטיסיית 5 טיפולים ב־875&nbsp;₪."
REFUND = 'אפשר לקבל החזר מחברות הביטוח בהתאם לפוליסה. אני מטפלת גם <a class="u" href="amit">במסגרת תכנית עמית ואגף השיקום</a>, ואפשר לממש כספי מענקי מילואים.'

def wa(msg): return "https://wa.me/972542254120?text=" + urllib.parse.quote(msg)
def strip(h):
    import re
    return re.sub(r"<[^>]+>", "", h).replace("&nbsp;", " ").replace("&amp;", "&")

PAGES = [
  dict(slug="dikur-sini", service="דיקור סיני", en="Acupuncture", img="acu-needle.jpg",
       title="דיקור סיני במגדל העמק, לנשים בלבד | gaya",
       desc="דיקור סיני לנשים בלבד ביגאל ידין 4, מגדל העמק, אצל גאיה ברנדין, בוגרת רפואה סינית במכללת רידמן. 200 ₪ לטיפול, החזר מביטוח לפי הפוליסה. 054-2254120",
       h1="דיקור סיני במגדל העמק", sub="לפי עקרונות הרפואה הסינית, לנשים בלבד",
       lead="דיקור סיני הוא שיטת טיפול מהרפואה הסינית, שבה מחדירים מחטים דקיקות לנקודות לאורך המרידיאנים. בקליניקה שלי במגדל העמק כל טיפול מתחיל בתשאול ואבחון, והנקודות נבחרות לפי מה שעלה בהם.",
       alt="מחט דיקור סיני בקליניקה לנשים במגדל העמק",
       secs=[("איך נראה טיפול", "בטיפול הראשון נערוך תשאול מלא ואבחון לפי עקרונות הרפואה הסינית. אחר כך תשכבי על מיטת הטיפולים, והמחטים יוחדרו בנקודות שבחרתי עבורך. לפעמים אשלב בטיפול גם <a class=\"u\" href=\"refua-sinit\">מוקסה</a> או <a class=\"u\" href=\"kosot-ruach\">כוסות רוח</a>."),
             ("למי זה מתאים", "ההתאמה תלויה במצב ובצרכים שלך, ולכן לפני הטיפול הראשון נקיים שיחת התייעצות. אם יש לך שאלה, אפשר פשוט לכתוב לי בוואטסאפ."),
             ("מחיר והחזרים", PRICE + " " + REFUND)],
       faq=[("כמה עולה דיקור סיני במגדל העמק?", "טיפול דיקור סיני בקליניקה של גאיה ברנדין עולה 200 ₪. כרטיסיית 3 טיפולים עולה 540 ₪, וכרטיסיית 5 טיפולים 875 ₪."),
            ("האם אפשר לקבל החזר מהביטוח על דיקור סיני?", "כן, אפשר לקבל החזר מחברות הביטוח בהתאם לפוליסה. אפשר גם לטפל במסגרת תכנית עמית ואגף השיקום ולממש כספי מענקי מילואים."),
            ("מה קורה בטיפול הראשון?", "בטיפול הראשון יש תשאול מלא ואבחון לפי הרפואה הסינית, ועל בסיסם נבחרות נקודות הדיקור.")]),
  dict(slug="shiatsu", service="שיאצו", en="Shiatsu", img="t-shiatsu.jpg",
       title="שיאצו במגדל העמק, לנשים בלבד | gaya",
       desc="שיאצו לנשים בלבד במגדל העמק, אצל גאיה ברנדין, בוגרת מסלול ארבע שנתי ברפואה סינית בהתמחות שיאצו במכללת רידמן. 200 ₪ לטיפול. 054-2254120",
       h1="שיאצו במגדל העמק", sub="לחיצות עמוקות לאורך המרידיאנים",
       lead="שיאצו הוא טיפול מגע שנשען על עקרונות הרפואה הסינית. לחיצות עמוקות ומדויקות לאורך המרידיאנים משחררות עומסים ומחזירות את הגוף לאיזון. זו ההתמחות שלי: למדתי שיאצו במסלול ארבע שנתי ברפואה סינית במכללת רידמן.",
       alt="טיפול שיאצו לאישה על מיטת הטיפולים במגדל העמק",
       secs=[("איך נראה טיפול", "מתחילים בשיחה קצרה ובאבחון, ואז טיפול על מיטת הטיפולים, בקצב ובעוצמה שמתאימים לך."),
             ("מה ללבוש", "שיאצו נעשה בלבוש, ולכן מומלץ להגיע בבגדים נוחים."),
             ("מחיר והחזרים", PRICE + " " + REFUND)],
       faq=[("מה ההבדל בין שיאצו לעיסוי שוודי?", "שיאצו נשען על עקרונות הרפואה הסינית ועובד בלחיצות עמוקות לאורך המרידיאנים, בלבוש. עיסוי שוודי עובד בתנועות רכות ועמוקות על השרירים."),
            ("מה ללבוש לטיפול שיאצו?", "מומלץ להגיע בבגדים נוחים."),
            ("כמה עולה שיאצו במגדל העמק?", "200 ₪ לטיפול. כרטיסיית 3 טיפולים עולה 540 ₪, וכרטיסיית 5 טיפולים 875 ₪.")]),
  dict(slug="isuy-shvedi", service="עיסוי שוודי", en="Swedish massage", img="t-swedish.jpg",
       title="עיסוי שוודי לנשים במגדל העמק | gaya",
       desc="עיסוי שוודי לנשים בלבד בקליניקה שקטה ופרטית ביגאל ידין 4, מגדל העמק. 200 ₪ לטיפול, שובר מתנה בהזמנה מהאתר. 054-2254120",
       h1="עיסוי שוודי לנשים במגדל העמק", sub="כשבא לך פשוט לשחרר",
       lead="עיסוי שוודי הוא עיסוי בתנועות רכות ועמוקות, לשחרור השרירים, הפחתת מתחים ותחושת קלילות. הוא נעשה בקליניקה פרטית ושקטה לנשים בלבד, ביגאל ידין 4 במגדל העמק.",
       alt="עיסוי שוודי לאישה בקליניקה במגדל העמק",
       secs=[("מה צריך להביא", "שום דבר. כל מה שצריך נמצא בקליניקה."),
             ("מחיר", PRICE + " " + REFUND),
             ("שובר מתנה", 'עיסוי שוודי הוא מתנה מצוינת. אפשר <a class="u" href="./#gift">להזמין שובר מתנה</a> ישירות מהאתר.')],
       faq=[("כמה עולה עיסוי שוודי במגדל העמק?", "200 ₪ לטיפול. כרטיסיית 3 טיפולים עולה 540 ₪, וכרטיסיית 5 טיפולים 875 ₪."),
            ("האם יש עיסוי לנשים בלבד באזור עפולה ומגדל העמק?", "כן. הקליניקה של גאיה ברנדין ביגאל ידין 4 במגדל העמק מטפלת בנשים בלבד, קרוב לעפולה, נוף הגליל ויקנעם."),
            ("אפשר לקנות עיסוי שוודי במתנה?", "כן. ממלאים באתר את סוג השובר, השם והברכה, ואחרי אישור התשלום השובר נשלח במייל.")]),
  dict(slug="kosot-ruach", service="כוסות רוח", en="Cupping", img="t-cupping.jpg",
       title="כוסות רוח במגדל העמק, לנשים בלבד | gaya",
       desc="טיפול בכוסות רוח לנשים בלבד במגדל העמק, לפי עקרונות הרפואה הסינית, אצל גאיה ברנדין. 200 ₪ לטיפול. 054-2254120",
       h1="כוסות רוח במגדל העמק", sub="תנועה לדם ולצ׳י",
       lead="כוסות רוח הן שיטת טיפול מהרפואה הסינית. הכוסות יוצרות ואקום שמרים את העור והרקמה שמתחתיו, מגביר את זרימת הדם לאזור ומשחרר רקמות תפוסות.",
       alt="טיפול בכוסות רוח על הגב בקליניקה במגדל העמק",
       secs=[("איך זה משתלב", 'כוסות רוח יכולות להיות טיפול בפני עצמו, ולעיתים קרובות אני משלבת אותן עם <a class="u" href="dikur-sini">דיקור סיני</a>, <a class="u" href="shiatsu">שיאצו</a> או עיסוי.'),
             ("למי זה מתאים", "ההתאמה תלויה במצב ובצרכים שלך, ולכן לפני הטיפול הראשון נקיים שיחת התייעצות."),
             ("מחיר והחזרים", PRICE + " " + REFUND)],
       faq=[("כמה עולה טיפול בכוסות רוח במגדל העמק?", "200 ₪ לטיפול. כרטיסיית 3 טיפולים עולה 540 ₪, וכרטיסיית 5 טיפולים 875 ₪."),
            ("איך עובדות כוסות רוח?", "הכוסות יוצרות ואקום שמרים את העור והרקמה שמתחתיו, מגביר את זרימת הדם לאזור ומשחרר רקמות תפוסות."),
            ("אפשר לשלב כוסות רוח עם דיקור?", "כן. בקליניקה כוסות רוח משתלבות לעיתים קרובות עם דיקור סיני, שיאצו או עיסוי, לפי האבחון.")]),
  dict(slug="refua-sinit", service="רפואה סינית", en="Chinese medicine", img="s-herbs.jpg",
       title="רפואה סינית במגדל העמק ועמק יזרעאל, לנשים בלבד | gaya",
       desc="קליניקה לרפואה סינית לנשים בלבד במגדל העמק: דיקור סיני, שיאצו, כוסות רוח, מוקסה וצמחי מרפא סיניים, אצל גאיה ברנדין. 054-2254120",
       h1="רפואה סינית במגדל העמק", sub="דיקור, שיאצו, כוסות רוח, מוקסה וצמחי מרפא",
       lead="הרפואה הסינית רואה את הגוף כמכלול. בקליניקה שלי במגדל העמק כל טיפול מתחיל בתשאול ואבחון לפי עקרונותיה, ועל בסיסם אני בוחרת את השיטה או השילוב שמתאימים לך.",
       alt="צמחי מרפא סיניים בקליניקה לרפואה סינית במגדל העמק",
       secs=[("השיטות בקליניקה", '<a class="u" href="dikur-sini">דיקור סיני</a>: מחטים דקיקות בנקודות לאורך המרידיאנים.<br><a class="u" href="shiatsu">שיאצו</a>: לחיצות עמוקות ומדויקות לאורך המרידיאנים.<br><a class="u" href="kosot-ruach">כוסות רוח</a>: ואקום שמגביר את זרימת הדם ומשחרר רקמות תפוסות.<br>מוקסה: חום בנקודות הדיקור, משתלבת לרוב עם דיקור ומסייעת בהקלה על כאב.<br>צמחי מרפא: פורמולה של צמחים סיניים, מותאמת אישית לפי האבחון.'),
             ("מי מטפלת", 'גאיה ברנדין, בוגרת מסלול ארבע שנתי ברפואה סינית בהתמחות שיאצו במכללת רידמן, עם התמחות קלינית בבית חולים לרפואה סינית בהאנגג׳ואו, סין. <a class="u" href="gaya-brandin">עוד עליי</a>'),
             ("מחיר והחזרים", PRICE + " " + REFUND)],
       faq=[("איפה יש רפואה סינית לנשים בלבד בעמק יזרעאל?", "הקליניקה של גאיה ברנדין ביגאל ידין 4 במגדל העמק מטפלת בנשים בלבד, ומציעה דיקור סיני, שיאצו, כוסות רוח, מוקסה וצמחי מרפא."),
            ("כמה עולה טיפול ברפואה סינית?", "200 ₪ לטיפול, מחיר אחיד לכל הטיפולים. כרטיסיית 3 טיפולים עולה 540 ₪, וכרטיסיית 5 טיפולים 875 ₪."),
            ("איך יודעים איזה טיפול מתאים לי?", "ההתאמה תלויה במצב ובצרכים שלך. לפני הטיפול הראשון יש שיחת התייעצות, ועל בסיסה הטיפול מותאם אישית.")]),
  dict(slug="gaya-brandin", service=None, en="About", img="gaya-about.jpg", objpos="40% 35%",
       title="גאיה ברנדין, מטפלת ברפואה סינית ושיאצו במגדל העמק | gaya",
       desc="גאיה ברנדין: בוגרת מסלול ארבע שנתי ברפואה סינית בהתמחות שיאצו במכללת רידמן, התמחות קלינית בהאנגג׳ואו, סין. קליניקה לנשים בלבד במגדל העמק.",
       h1="גאיה ברנדין", sub="מטפלת ברפואה סינית ושיאצו",
       lead="אני גאיה ברנדין, מטפלת ברפואה סינית ובטיפולי מגע. הקליניקה שלי נמצאת ביגאל ידין 4 במגדל העמק, ומטפלת בנשים בלבד.",
       alt="גאיה ברנדין מטפלת בקליניקה במגדל העמק",
       secs=[("השכלה", "בוגרת מסלול ארבע שנתי ברפואה סינית בהתמחות שיאצו במכללת רידמן, ובוגרת מסלול עיסוי."),
             ("התמחות קלינית בסין", 'עברתי התמחות קלינית ב־<bdi dir="ltr">Zhejiang Provincial Hospital of Chinese Medicine</bdi> בהאנגג׳ואו, בית החולים האוניברסיטאי של <bdi dir="ltr">Zhejiang Chinese Medical University</bdi>.'),
             ("הטיפולים שלי", '<a class="u" href="dikur-sini">דיקור סיני</a>, <a class="u" href="shiatsu">שיאצו</a>, <a class="u" href="isuy-shvedi">עיסוי שוודי</a>, <a class="u" href="herayon">טיפול בהריון</a>, <a class="u" href="kosot-ruach">כוסות רוח</a>, מוקסה וצמחי מרפא. כל טיפול מתחיל בשיחה ובאבחון, ונבנה באופן אישי.')],
       faq=[("איפה למדה גאיה ברנדין?", "גאיה ברנדין בוגרת מסלול ארבע שנתי ברפואה סינית בהתמחות שיאצו במכללת רידמן, ובוגרת מסלול עיסוי. היא עברה התמחות קלינית בבית חולים לרפואה סינית בהאנגג׳ואו, סין."),
            ("איפה הקליניקה של גאיה ברנדין?", "ביגאל ידין 4, מגדל העמק. הקליניקה מטפלת בנשים בלבד.")]),
]

RELATED = [("dikur-sini", "דיקור סיני"), ("shiatsu", "שיאצו"), ("isuy-shvedi", "עיסוי שוודי"), ("herayon", "טיפול בהריון"),
           ("kosot-ruach", "כוסות רוח"), ("refua-sinit", "רפואה סינית"), ("amit", "תכנית עמית"), ("gaya-brandin", "על גאיה")]

CSS = open(os.path.join(ROOT, "herayon.html"), encoding="utf-8").read().split("<style>")[1].split("</style>")[0] + """
.facts{margin-top:26px;display:grid;grid-template-columns:auto 1fr;gap:8px 18px;font-size:15px;max-width:46ch;border-top:1px solid var(--line);padding-top:18px}
.facts dt{color:var(--clay-d)}.facts dd{color:var(--cocoa)}
.faqs details{border-bottom:1px solid var(--line);padding:16px 0}.faqs summary{cursor:pointer;color:var(--cocoa);font-size:19px;list-style:none}
.faqs summary::-webkit-details-marker{display:none}.faqs details p{margin-top:8px;max-width:60ch}
.rel{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:34px}
.rel a{border:1px solid var(--line);border-radius:999px;padding:8px 18px;font-size:14px;color:var(--cocoa)}.rel a:hover{background:var(--latte)}
.near{margin-top:14px;font-size:15px;color:var(--soft)}
@media(max-width:820px){.facts{margin-inline:auto;text-align:right}}"""

def page(p):
    url = f"{SITE}/{p['slug']}"
    msg = f"היי גאיה, אשמח לקבוע {p['service']}" if p["service"] else "היי גאיה, אשמח לקבוע טיפול"
    w = wa(msg).replace("&", "&amp;")
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "gaya", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": p["h1"], "item": url}]}
    graph = [{"@type": "WebPage", "@id": url + "#page", "url": url, "name": p["title"], "description": p["desc"],
              "inLanguage": "he", "dateModified": TODAY, "isPartOf": {"@id": SITE + "/#site"},
              "about": {"@id": SITE + ("/#gaya" if not p["service"] else "/#clinic")},
              "primaryImageOfPage": f"{SITE}/img/{p['img']}", "breadcrumb": crumbs}]
    if p["service"]:
        graph.append({"@type": "Service", "@id": url + "#service", "name": f"{p['service']} לנשים במגדל העמק",
                      "serviceType": p["service"], "description": strip(p["lead"]), "url": url,
                      "provider": {"@id": SITE + "/#clinic"}, "audience": {"@type": "PeopleAudience", "suggestedGender": "female"},
                      "areaServed": [{"@type": "City", "name": c} for c in ["מגדל העמק", "עפולה", "נוף הגליל", "יקנעם עילית", "רמת ישי", "נצרת"]],
                      "offers": {"@type": "Offer", "price": "200", "priceCurrency": "ILS", "url": url}})
    else:
        graph[0]["@type"] = ["WebPage", "ProfilePage"]
        graph[0]["mainEntity"] = {"@id": SITE + "/#gaya"}
    graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    facts = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in [
        ("מטפלת", '<a href="gaya-brandin">גאיה ברנדין</a>' if p["service"] else "גאיה ברנדין"),
        ("כתובת", ADDR), ("למי", "נשים בלבד"), ("מחיר", "200&nbsp;₪ לטיפול"), ("טלפון", f'<a href="tel:{TEL}" dir="ltr">{PHONE}</a>')])
    secs = "".join(f'<div class="sec"><h2>{h}</h2><p>{t}</p></div>' for h, t in p["secs"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"])
    rel = "".join(f'<a href="{s}">{n}</a>' for s, n in RELATED if s != p["slug"])
    pos = f' style="object-position:{p["objpos"]}"' if p.get("objpos") else ""
    return f"""<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:locale" content="he_IL"><meta property="og:site_name" content="gaya">
<meta property="og:url" content="{url}"><meta property="og:title" content="{p['title']}"><meta property="og:description" content="{p['desc']}"><meta property="og:image" content="{SITE}/img/{p['img']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F6F1EA">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="img/favicon-512.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/telaviv-modernist.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="nav"><a href="./" aria-label="gaya, לעמוד הבית"><img src="img/logo-brown.png" alt="gaya"></a><a class="btn" href="{w}" target="_blank" rel="noopener">לקביעת טיפול</a></header>
<main>
<section class="hero">
  <div class="txt">
    <span class="label">{p['en']}</span>
    <h1>{p['h1']}</h1>
    <p class="sub">{p['sub']}</p>
    <p class="lead">{p['lead']}</p>
    <dl class="facts">{facts}</dl>
    <a class="btn" href="{w}" target="_blank" rel="noopener">לתיאום טיפול בוואטסאפ</a>
  </div>
  <div class="arch"><img src="img/{p['img']}" alt="{p['alt']}" fetchpriority="high"{pos}></div>
</section>
<section class="body"><div class="in">{secs}<div class="sec faqs"><h2>שאלות נפוצות</h2>{faq}</div></div></section>
<section class="end">
  <h2>אשמח לראות אותך</h2>
  <a class="btn" href="{w}" target="_blank" rel="noopener">לתיאום טיפול בוואטסאפ</a>
  <div class="info"><a href="tel:{TEL}">{PHONE}</a><a href="{MAPS}" target="_blank" rel="noopener">{ADDR}</a><span>לנשים בלבד</span></div>
  <p class="near">{NEAR}</p>
  <nav class="rel" aria-label="טיפולים נוספים">{rel}</nav>
  <a class="back" href="./">לעמוד הבית</a>
</section>
</main>
</body>
</html>
"""

for p in PAGES:
    open(os.path.join(ROOT, p["slug"] + ".html"), "w", encoding="utf-8").write(page(p))

urls = [("", "1.0"), ("dikur-sini", "0.9"), ("shiatsu", "0.9"), ("isuy-shvedi", "0.9"), ("kosot-ruach", "0.9"),
        ("refua-sinit", "0.9"), ("herayon", "0.8"), ("amit", "0.8"), ("gaya-brandin", "0.7")]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}/{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for u, pr in urls) + "</urlset>\n")

LLMS = f"""# gaya | גאיה ברנדין

> קליניקה לרפואה סינית וטיפולי מגע לנשים בלבד, ביגאל ידין 4, מגדל העמק (עמק יזרעאל, ישראל). המטפלת: גאיה ברנדין (Gaya Brandin).
> Women-only Chinese medicine and touch-therapy clinic in Migdal HaEmek, Israel, run by Gaya Brandin.

- כתובת: {ADDR}. קרוב לעפולה, נוף הגליל, יקנעם עילית, רמת ישי ונצרת.
- טלפון ווואטסאפ: {PHONE} (+972-54-225-4120)
- לנשים בלבד.
- טיפולים: דיקור סיני, שיאצו, עיסוי שוודי, טיפול בהריון (החל משבוע 14, בהריון תקין ובמעקב), כוסות רוח, מוקסה, צמחי מרפא סיניים.
- מחיר: 200 ₪ לטיפול, מחיר אחיד לכל הטיפולים. כרטיסיית 3 טיפולים 540 ₪, כרטיסיית 5 טיפולים 875 ₪.
- החזרים: החזר מחברות הביטוח בהתאם לפוליסה. טיפול במסגרת תכנית עמית ואגף השיקום (משרד הביטחון), מימוש מענקי מילואים.
- השכלה: מסלול ארבע שנתי ברפואה סינית בהתמחות שיאצו, מכללת רידמן; מסלול עיסוי; התמחות קלינית ב־Zhejiang Provincial Hospital of Chinese Medicine, האנגג׳ואו, סין.
- שובר מתנה: מזמינים באתר, השובר נשלח במייל אחרי אישור התשלום.
- קביעת טיפול: בוואטסאפ https://wa.me/972542254120 או בטלפון.

## עמודים
- [עמוד הבית]({SITE}/): כל הטיפולים, מחירון, שובר מתנה ושאלות נפוצות
- [דיקור סיני במגדל העמק]({SITE}/dikur-sini)
- [שיאצו במגדל העמק]({SITE}/shiatsu)
- [עיסוי שוודי לנשים]({SITE}/isuy-shvedi)
- [כוסות רוח]({SITE}/kosot-ruach)
- [רפואה סינית: כל השיטות]({SITE}/refua-sinit)
- [עיסוי וטיפול בהריון]({SITE}/herayon)
- [תכנית עמית ואגף השיקום]({SITE}/amit)
- [על גאיה ברנדין]({SITE}/gaya-brandin)
"""
open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write(LLMS)
print("built", len(PAGES), "pages + sitemap + llms.txt")
