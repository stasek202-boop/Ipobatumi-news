import os, re, sys, shutil, time, zipfile
root = sys.argv[1]
ZIP = sys.argv[2]
OLD = "kvartira-pirosmani-16a-batumi-43-m2.html"
NEW = "kvartira-angisa-10-batumi-73-m2.html"
backup = os.path.expanduser("~/backup-angisa10-" + time.strftime("%Y%m%d-%H%M%S"))

SUB = {
 "": [("Квартира 1+1 на ул. Пиросмани, 16а, Батуми", "Квартира 2+1 на 2-м тупике Ангиса, 10, Батуми"),
      ("Батуми · ул. Пиросмани, 16а · 21 этаж из 35", "Батуми · 2-й тупик Ангиса, 10 · 73 м²"),
      ("Батуми · ул. Пиросмани · прямой вид на море", "Батуми · 2-й тупик Ангиса · вид на море"),
      ("Квартира 1+1, 43 м² с прямым видом на море", "Квартира 2+1, 73 м² с современным ремонтом и видом на море"),
      ("$90 000", "$200 000"), ("$520", "$1 150")],
 "en": [("1+1 apartment at 16a Pirosmani Street, Batumi", "2+1 apartment at 2nd Angisa Dead End 10, Batumi"), ("$90,000", "$200,000"), ("$520", "$1,150")],
 "ka": [("1+1 ბინა ფიროსმანის ქ. 16ა-ში, ბათუმი", "2+1 ბინა ანგისას მე-2 ჩიხი 10-ში, ბათუმი"), ("$90 000", "$200 000"), ("$520", "$1 150")],
}
SPAN = {
 "en": ("Batumi · 2nd Angisa Dead End, 10 · 73 m²", "Batumi · 2nd Angisa Dead End · sea view", "2+1 apartment, 73 m² with modern renovation and a sea view"),
 "ka": ("ბათუმი · ანგისას მე-2 ჩიხი, 10 · 73 მ²", "ბათუმი · ანგისას მე-2 ჩიხი · ზღვის ხედი", "ბინა 2+1, 73 მ² თანამედროვე რემონტითა და ზღვის ხედით"),
}

def keep(rel):
    dst = os.path.join(backup, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(os.path.join(root, rel), dst)

card = re.compile(r"<article\b(?:(?!</article>).)*</article>", re.S)

def make(block, d):
    b = block.replace(OLD, NEW).replace("pirosmani16a-43-cover.webp", "angisa10-73-cover.webp")
    if d:
        sub = SPAN[d][0] if "#5B6475" in re.search(r"<span style=\"[^\"]*\">", b).group(0) else SPAN[d][1]
        b = re.sub(r"(<span style=\"font-size:13px[^\"]*\">).*?(</span>)", lambda m: m.group(1) + sub + m.group(2), b, count=1)
        b = re.sub(r"(<h4[^>]*>).*?(</h4>)", lambda m: m.group(1) + SPAN[d][2] + m.group(2), b, count=1)
    for a, c in SUB[d]:
        b = b.replace(a, c)
    low = b.lower()
    assert "pirosmani" not in low and "пиросмани" not in low and "ფიროსმან" not in low and "43 м" not in low and "43 m" not in low and "43 მ" not in low, b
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
    add = "".join("<url><loc>https://ipobatumi.ru/%s%s</loc><lastmod>2026-12-07</lastmod></url>\n" % (p, NEW) for p in ("", "en/", "ka/"))
    edits["sitemap.xml"] = (sm.replace("</urlset>", add + "</urlset>"), 3)

z = zipfile.ZipFile(ZIP)
for n in z.namelist():
    if not n.endswith("/"):
        assert "angisa" in n and ".." not in n, n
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
