import os, re, sys, shutil, time, zipfile
root = sys.argv[1]
ZIP = sys.argv[2]
OLD = "kvartira-angisa-10-batumi-73-m2.html"
NEW = "kvartira-new-line-pushkina-79-batumi-37-m2.html"
backup = os.path.expanduser("~/backup-pushkina79-" + time.strftime("%Y%m%d-%H%M%S"))

SUB = {
 "": [("Квартира 2+1 на 2-м тупике Ангиса, 10, Батуми", "Квартира 1+1 в New Line на ул. Пушкина, 79, Батуми"),
      ("Батуми · 2-й тупик Ангиса, 10 · 73 м²", "Батуми · ул. Пушкина, 79 · New Line · 12 этаж"),
      ("Батуми · 2-й тупик Ангиса · вид на море", "Батуми · ул. Пушкина · New Line · 12 этаж"),
      ("Квартира 2+1, 73 м² с современным ремонтом и видом на море", "Квартира 1+1, 37,1 м² с современным ремонтом в New Line"),
      ("$200 000", "$86 000"), ("$1 150", "$490")],
 "en": [("2+1 apartment at 2nd Angisa Dead End 10, Batumi", "1+1 apartment in New Line at 79 Pushkin Street, Batumi"), ("$200,000", "$86,000"), ("$1,150", "$490")],
 "ka": [("2+1 ბინა ანგისას მე-2 ჩიხი 10-ში, ბათუმი", "1+1 ბინა New Line-ში, პუშკინის ქ. 79, ბათუმი"), ("$200 000", "$86 000"), ("$1 150", "$490")],
}
SPAN = {
 "en": ("Batumi · 79 Pushkin Street · New Line · 12th floor", "Batumi · Pushkin Street · New Line · 12th floor", "1+1 apartment, 37.1 m² with modern renovation in New Line"),
 "ka": ("ბათუმი · პუშკინის ქ. 79 · New Line · მე-12 სართული", "ბათუმი · პუშკინის ქუჩა · New Line · მე-12 სართული", "ბინა 1+1, 37,1 მ² თანამედროვე რემონტით New Line-ში"),
}

def keep(rel):
    dst = os.path.join(backup, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(os.path.join(root, rel), dst)

card = re.compile(r"<article\b(?:(?!</article>).)*</article>", re.S)

def make(block, d):
    b = block.replace(OLD, NEW).replace("angisa10-73-cover.webp", "pushkina79-37-cover.webp")
    if d:
        sub = SPAN[d][0] if "#5B6475" in re.search(r"<span style=\"[^\"]*\">", b).group(0) else SPAN[d][1]
        b = re.sub(r"(<span style=\"font-size:13px[^\"]*\">).*?(</span>)", lambda m: m.group(1) + sub + m.group(2), b, count=1)
        b = re.sub(r"(<h4[^>]*>).*?(</h4>)", lambda m: m.group(1) + SPAN[d][2] + m.group(2), b, count=1)
    for a, c in SUB[d]:
        b = b.replace(a, c)
    low = b.lower()
    assert "angisa" not in low and "ангис" not in low and "ანგის" not in low and "73 м" not in low and "73 m" not in low and "73 მ" not in low and "200" not in low and "1 150" not in low and "1,150" not in low, b
    return b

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
    add = "".join("<url><loc>https://ipobatumi.ru/%s%s</loc><lastmod>2026-12-08</lastmod></url>\n" % (p, NEW) for p in ("", "en/", "ka/"))
    edits["sitemap.xml"] = (sm.replace("</urlset>", add + "</urlset>"), 3)

z = zipfile.ZipFile(ZIP)
for n in z.namelist():
    if not n.endswith("/"):
        assert "pushkina" in n and ".." not in n, n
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
