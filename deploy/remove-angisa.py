import glob, os, re, sys, shutil, time
root = sys.argv[1]
SLUG = "studiya-angisa-batumi-30-m2"
backup = os.path.expanduser("~/backup-angisa-" + time.strftime("%Y%m%d-%H%M%S"))

def keep(rel):
    dst = os.path.join(backup, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(os.path.join(root, rel), dst)

def write(rel, new):
    keep(rel)
    open(os.path.join(root, rel), "w", encoding="utf-8").write(new)

card = re.compile(r"<article\b(?:(?!</article>).)*</article>[ \t]*\n?", re.S)
for d in ("", "en", "ka"):
    for f in glob.glob(os.path.join(root, d, "*.html")):
        rel = os.path.relpath(f, root)
        if os.path.basename(f) == SLUG + ".html":
            continue
        old = open(f, encoding="utf-8").read()
        n = [0]
        def drop(m):
            if SLUG + ".html" in m.group(0):
                n[0] += 1
                return ""
            return m.group(0)
        new = card.sub(drop, old)
        if n[0]:
            write(rel, new)
            print("cards removed", n[0], rel)

sm = os.path.join(root, "sitemap.xml")
old = open(sm, encoding="utf-8").read()
new = re.sub(r"[ \t]*<url>(?:(?!</url>).)*?" + SLUG + r"(?:(?!</url>).)*</url>[ \t]*\n?", "", old, flags=re.S)
if new != old:
    write("sitemap.xml", new)
    print("sitemap cleaned")

files = [os.path.join(d, SLUG + ".html") for d in ("", "en", "ka")]
files += [os.path.relpath(f, root) for p in ("angisa-30-*", "og-angisa-30*")
          for f in glob.glob(os.path.join(root, "assets", "img", p))]
for rel in files:
    if os.path.isfile(os.path.join(root, rel)):
        keep(rel)
        os.remove(os.path.join(root, rel))
        print("moved out", rel)

left = []
for base, _, names in os.walk(root):
    for name in names:
        if name.endswith((".html", ".xml", ".txt", ".json", ".js")):
            p = os.path.join(base, name)
            if SLUG in open(p, encoding="utf-8", errors="ignore").read():
                left.append(os.path.relpath(p, root))
print("references left", left)
print("backup", backup)
