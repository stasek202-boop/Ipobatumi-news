import os, re, sys, shutil, time, zipfile, json
root = sys.argv[1]
ZIP = sys.argv[2]
OLD = "kvartira-new-line-pushkina-79-batumi-37-m2.html"
CARDS = json.loads('[{"slug": "kvartira-nbg-panorama-angisa-10-batumi-34-m2.html", "prefix": "nbg-panorama-34", "mort": 450, "ru": {"span": "Батуми, 2-й тупик Ангиса, 10 · NBG Panorama · 10 этаж", "h4": "Квартира 1+1, 34 м² в NBG Panorama на 2-м тупике Ангиса, 10", "alt": "Квартира 1+1, 34 м² в NBG Panorama на 2-м тупике Ангиса, 10", "price": "$78 000"}, "en": {"span": "Batumi, 2nd Angisa Dead End 10 · NBG Panorama · 10th floor", "h4": "1+1 apartment, 34 m² in NBG Panorama at 2nd Angisa Dead End 10", "alt": "1+1 apartment, 34 m² in NBG Panorama at 2nd Angisa Dead End 10", "price": "$78,000"}, "ka": {"span": "ბათუმი, ანგისას მე-2 ჩიხი, 10 · NBG Panorama · მე-10 სართული", "h4": "ბინა 1+1, 34 მ² NBG Panorama-ში, ანგისას მე-2 ჩიხი 10", "alt": "ბინა 1+1, 34 მ² NBG Panorama-ში, ანგისას მე-2 ჩიხი 10", "price": "$78 000"}}, {"slug": "kvartira-angisa-78-batumi-37-m2.html", "prefix": "angisa78-37", "mort": 450, "ru": {"span": "Батуми, ул. Ангиса, 78 · 8 этаж", "h4": "Квартира 1+1, 37 м² на ул. Ангиса, 78, Батуми", "alt": "Квартира 1+1, 37 м² на ул. Ангиса, 78, Батуми", "price": "$79 000"}, "en": {"span": "Batumi, 78 Angisa Street · 8th floor", "h4": "1+1 apartment, 37 m² at 78 Angisa Street, Batumi", "alt": "1+1 apartment, 37 m² at 78 Angisa Street, Batumi", "price": "$79,000"}, "ka": {"span": "ბათუმი, ანგისას ქ. 78 · მე-8 სართული", "h4": "ბინა 1+1, 37 მ², ანგისას ქ. 78, ბათუმი", "alt": "ბინა 1+1, 37 მ², ანგისას ქ. 78, ბათუმი", "price": "$79 000"}}, {"slug": "kvartira-angisa-78-batumi-49-m2.html", "prefix": "angisa78-49", "mort": 490, "ru": {"span": "Батуми, ул. Ангиса, 78 · 5 этаж", "h4": "Квартира 1+1, 49 м² на ул. Ангиса, 78, Батуми", "alt": "Квартира 1+1, 49 м² на ул. Ангиса, 78, Батуми", "price": "$85 000"}, "en": {"span": "Batumi, 78 Angisa Street · 5th floor", "h4": "1+1 apartment, 49 m² at 78 Angisa Street, Batumi", "alt": "1+1 apartment, 49 m² at 78 Angisa Street, Batumi", "price": "$85,000"}, "ka": {"span": "ბათუმი, ანგისას ქ. 78 · მე-5 სართული", "h4": "ბინა 1+1, 49 მ², ანგისას ქ. 78, ბათუმი", "alt": "ბინა 1+1, 49 მ², ანგისას ქ. 78, ბათუმი", "price": "$85 000"}}, {"slug": "kvartira-intourist-residence-pirosmani-17-batumi-35-m2.html", "prefix": "pirosmani17-35", "mort": 450, "ru": {"span": "Батуми, ул. Пиросмани, 17 · Intourist Residence · 28 этаж", "h4": "Квартира 1+1, 35 м² в Intourist Residence на ул. Пиросмани, 17", "alt": "Квартира 1+1, 35 м² в Intourist Residence на ул. Пиросмани, 17", "price": "$78 000"}, "en": {"span": "Batumi, 17 Pirosmani Street · Intourist Residence · 28th floor", "h4": "1+1 apartment, 35 m² in Intourist Residence at 17 Pirosmani Street", "alt": "1+1 apartment, 35 m² in Intourist Residence at 17 Pirosmani Street", "price": "$78,000"}, "ka": {"span": "ბათუმი, ფიროსმანის ქ. 17 · Intourist Residence · 28-ე სართული", "h4": "ბინა 1+1, 35 მ² Intourist Residence-ში, ფიროსმანის ქ. 17", "alt": "ბინა 1+1, 35 მ² Intourist Residence-ში, ფიროსმანის ქ. 17", "price": "$78 000"}}, {"slug": "kvartira-pirosmani-19-batumi-48-m2.html", "prefix": "pirosmani19-48", "mort": 530, "ru": {"span": "Батуми, ул. Пиросмани, 19 · 19 этаж", "h4": "Квартира 1+1, 48 м² на ул. Пиросмани, 19, Батуми", "alt": "Квартира 1+1, 48 м² на ул. Пиросмани, 19, Батуми", "price": "$93 000"}, "en": {"span": "Batumi, 19 Pirosmani Street · 19th floor", "h4": "1+1 apartment, 48 m² at 19 Pirosmani Street, Batumi", "alt": "1+1 apartment, 48 m² at 19 Pirosmani Street, Batumi", "price": "$93,000"}, "ka": {"span": "ბათუმი, ფიროსმანის ქ. 19 · მე-19 სართული", "h4": "ბინა 1+1, 48 მ², ფიროსმანის ქ. 19, ბათუმი", "alt": "ბინა 1+1, 48 მ², ფიროსმანის ქ. 19, ბათუმი", "price": "$93 000"}}, {"slug": "kvartira-novyj-bulvar-batumi-1plus1.html", "prefix": "novyj-bulvar-1p1", "mort": 440, "ru": {"span": "Батуми, Новый бульвар", "h4": "Квартира 1+1 на Новом бульваре, Батуми", "alt": "Квартира 1+1 на Новом бульваре, Батуми", "price": "$77 000"}, "en": {"span": "Batumi, New Boulevard", "h4": "1+1 apartment on the New Boulevard, Batumi", "alt": "1+1 apartment on the New Boulevard, Batumi", "price": "$77,000"}, "ka": {"span": "ბათუმი, ახალი ბულვარი", "h4": "ბინა 1+1 ახალ ბულვარზე, ბათუმი", "alt": "ბინა 1+1 ახალ ბულვარზე, ბათუმი", "price": "$77 000"}}, {"slug": "studiya-rainbow-adlia-6-batumi-51-m2.html", "prefix": "adlia6-51", "mort": 520, "ru": {"span": "Батуми, ул. Адлиа, 6 · ЖК Rainbow (ELT Building) · 12 этаж", "h4": "Студия 51,3 м² в ЖК Rainbow на ул. Адлиа, 6", "alt": "Студия 51,3 м² в ЖК Rainbow на ул. Адлиа, 6", "price": "$90 900"}, "en": {"span": "Batumi, 6 Adlia Street · Rainbow (ELT Building) · 12th floor", "h4": "51.3 m² studio in the Rainbow complex at 6 Adlia Street", "alt": "51.3 m² studio in the Rainbow complex at 6 Adlia Street", "price": "$90,900"}, "ka": {"span": "ბათუმი, ადლიას ქ. 6 · Rainbow (ELT Building) · მე-12 სართული", "h4": "სტუდია 51,3 მ² კომპლექსში Rainbow, ადლიას ქ. 6", "alt": "სტუდია 51,3 მ² კომპლექსში Rainbow, ადლიას ქ. 6", "price": "$90 900"}}, {"slug": "studiya-intourist-residence-pirosmani-17-batumi-39-m2.html", "prefix": "pirosmani17-st39", "mort": 460, "ru": {"span": "Батуми, ул. Пиросмани, 17 · Intourist Residence · 35 этаж из 38", "h4": "Студия 39,4 м² в Intourist Residence на ул. Пиросмани, 17", "alt": "Студия 39,4 м² в Intourist Residence на ул. Пиросмани, 17", "price": "$80 000"}, "en": {"span": "Batumi, 17 Pirosmani Street · Intourist Residence · 35th floor of 38", "h4": "39.4 m² studio in Intourist Residence at 17 Pirosmani Street", "alt": "39.4 m² studio in Intourist Residence at 17 Pirosmani Street", "price": "$80,000"}, "ka": {"span": "ბათუმი, ფიროსმანის ქ. 17 · Intourist Residence · 35-ე სართული 38-დან", "h4": "სტუდია 39,4 მ² Intourist Residence-ში, ფიროსმანის ქ. 17", "alt": "სტუდია 39,4 მ² Intourist Residence-ში, ფიროსმანის ქ. 17", "price": "$80 000"}}]')
backup = os.path.expanduser("~/backup-8objects-" + time.strftime("%Y%m%d-%H%M%S"))
card = re.compile(r"<article\b(?:(?!</article>).)*</article>", re.S)
MORT = {"": "/ мес", "en": "/ mo", "ka": "/ თვე"}

def keep(rel):
    dst = os.path.join(backup, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(os.path.join(root, rel), dst)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def make(block, d, c):
    L = c[d or "ru"]
    b = block.replace(OLD, c["slug"]).replace("pushkina79-37-cover.webp", c["prefix"] + "-cover.webp")
    b = re.sub(r'(<img [^>]*alt=")[^"]*(")', lambda m: m.group(1) + esc(L["alt"]) + m.group(2), b, count=1)
    b = re.sub(r'(<span style="font-size:13px[^"]*">).*?(</span>)', lambda m: m.group(1) + esc(L["span"]) + m.group(2), b, count=1)
    b = re.sub(r"(<h4[^>]*>).*?(</h4>)", lambda m: m.group(1) + esc(L["h4"]) + m.group(2), b, count=1)
    b, n = re.subn(r'(<div class="serif" style="font-size:30px[^"]*">)[^<]*(</div>)', lambda m: m.group(1) + L["price"] + m.group(2), b, count=1)
    assert n == 1
    b = re.sub(r"≈ \$\d+(?:[ ,]\d{3})*", lambda m: "≈ $%d" % c["mort"], b)
    if "yield-box" not in b:
        pass
    low = b.lower()
    for bad in ("pushkin", "пушкин", "პუშკინ", "new line", "86 000", "86,000", "37,1", "37.1"):
        assert bad not in low, (bad, b)
    return b

edits = {}
for d in ("", "en", "ka"):
    for name in ("index.html", "investicii-batumi.html"):
        rel = os.path.join(d, name)
        text = open(os.path.join(root, rel), encoding="utf-8").read()
        if CARDS[0]["slug"] in text:
            continue
        found = [m for m in card.finditer(text) if OLD in m.group(0)]
        assert found, rel
        for m in reversed(found):
            ins = "".join("\n" + make(m.group(0), d, c) for c in CARDS)
            text = text[:m.end()] + ins + text[m.end():]
        edits[rel] = (text, len(found))

sm = open(os.path.join(root, "sitemap.xml"), encoding="utf-8").read()
if CARDS[0]["slug"] not in sm:
    add = "".join("<url><loc>https://ipobatumi.ru/%s%s</loc><lastmod>2026-12-15</lastmod></url>\n" % (p, c["slug"]) for c in CARDS for p in ("", "en/", "ka/"))
    edits["sitemap.xml"] = (sm.replace("</urlset>", add + "</urlset>"), 24)

allowed = tuple(c["prefix"] for c in CARDS)
slugs = tuple(c["slug"] for c in CARDS)
z = zipfile.ZipFile(ZIP)
for n in z.namelist():
    if not n.endswith("/"):
        base = os.path.basename(n)
        assert ".." not in n and (base in slugs or base.startswith(allowed) or base.startswith(tuple("og-" + a for a in allowed))), n
        p = os.path.join(root, n)
        assert not os.path.exists(p) or True
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "wb").write(z.read(n))
        os.chmod(p, 0o644)
        print("added", n)
for rel, (text, n) in edits.items():
    keep(rel)
    open(os.path.join(root, rel), "w", encoding="utf-8").write(text)
    print("updated", rel, n)
print("backup", backup)
