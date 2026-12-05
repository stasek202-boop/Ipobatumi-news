import os, re, sys, shutil, time, zipfile, io, urllib.request
root = sys.argv[1]
ZIP = sys.argv[2]
OLD = "kvartira-la-batumi-familia-49-m2.html"
NEW = "kvartira-pirosmani-16a-batumi-43-m2.html"
backup = os.path.expanduser("~/backup-pirosmani16a-" + time.strftime("%Y%m%d-%H%M%S"))

SUB = {
 "": [("Кухня-гостиная в квартире в La Batumi Familia, Батуми", "Квартира 1+1 на ул. Пиросмани, 16а, Батуми"),
      ("Батуми · ул. Элиава, 32 · La Batumi Familia · 8 этаж", "Батуми · ул. Пиросмани, 16а · 21 этаж из 35"),
      ("Батуми · Новый бульвар · 2-я линия", "Батуми · ул. Пиросмани · прямой вид на море"),
      ("Квартира 1+1, 49,7 м² с видом на море и горы", "Квартира 1+1, 43 м² с прямым видом на море"),
      ("$88 600", "$90 000"), ("$510", "$520")],
 "en": [("Kitchen-living room of an apartment in La Batumi Familia, Batumi", "1+1 apartment at 16a Pirosmani Street, Batumi"), ("$88,600", "$90,000"), ("$510", "$520")],
 "ka": [("სამზარეულო-მისაღები La Batumi Familia-ს ბინაში, ბათუმი", "1+1 ბინა ფიროსმანის ქ. 16ა-ში, ბათუმი"), ("$88 600", "$90 000"), ("$510", "$520")],
}
SPAN = {
 "en": ("Batumi · 16a Pirosmani Street · floor 21 of 35", "Batumi · Pirosmani Street · direct sea view", "1+1 apartment, 43 m² with a direct sea view"),
 "ka": ("ბათუმი · ფიროსმანის ქ. 16ა · 21-ე სართული 35-დან", "ბათუმი · ფიროსმანის ქუჩა · ზღვის პირდაპირი ხედი", "ბინა 1+1, 43 მ² ზღვის პირდაპირი ხედით"),
}

def keep(rel):
    dst = os.path.join(backup, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(os.path.join(root, rel), dst)

card = re.compile(r"<article\b(?:(?!</article>).)*</article>", re.S)

def make(block, d):
    b = block.replace(OLD, NEW).replace("familia-49-cover.webp", "pirosmani16a-43-cover.webp")
    if d:
        sub = SPAN[d][0] if "#5B6475" in re.search(r"<span style=\"[^\"]*\">", b).group(0) else SPAN[d][1]
        b = re.sub(r"(<span style=\"font-size:13px[^\"]*\">).*?(</span>)", lambda m: m.group(1) + sub + m.group(2), b, count=1)
        b = re.sub(r"(<h4[^>]*>).*?(</h4>)", lambda m: m.group(1) + SPAN[d][2] + m.group(2), b, count=1)
    for a, c in SUB[d]:
        b = b.replace(a, c)
    low = b.lower()
    assert "familia" not in low and "элиава" not in low and "eliava" not in low and "ელიავა" not in low, b
    return b

# prepare all edits first, write only if every one succeeded
edits = {}
for d in ("", "en", "ka"):
    for name in ("index.html", "investicii-batumi.html"):
        rel = os.path.join(d, name)
        text = open(os.path.join(root, rel), encoding="utf-8").read()
        if NEW in text:
            continue
        found = [m for m in card.finditer(text) if OLD in m.group(0)]
        assert found, rel
        for m in reversed(found):
            text = text[:m.end()] + "\n" + make(m.group(0), d) + text[m.end():]
        edits[rel] = (text, len(found))

sm = open(os.path.join(root, "sitemap.xml"), encoding="utf-8").read()
if NEW not in sm:
    add = "".join("<url><loc>https://ipobatumi.ru/%s%s</loc><lastmod>2026-12-05</lastmod></url>\n" % (p, NEW) for p in ("", "en/", "ka/"))
    edits["sitemap.xml"] = (sm.replace("</urlset>", add + "</urlset>"), 3)

z = zipfile.ZipFile(ZIP)
for n in z.namelist():
    if not n.endswith("/"):
        assert "pirosmani" in n and ".." not in n, n
        p = os.path.join(root, n)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "wb").write(z.read(n))
        os.chmod(p, 0o644)
        print("added", n)
for rel, (text, n) in edits.items():
    keep(rel)
    open(os.path.join(root, rel), "w", encoding="utf-8").write(text)
    print("updated", rel, n)
print("backup", backup)
