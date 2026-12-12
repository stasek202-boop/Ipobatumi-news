# Элиава 32 (La Batumi Familia, 49,7 м²): цена 88 600 $ -> 92 000 $. Запуск: python3 price-eliava32.py <корень сайта>
import os, re, sys, glob, shutil, time
PAGE = "kvartira-la-batumi-familia-49-m2.html"
if len(sys.argv) > 1:
    root = sys.argv[1]
else:
    found = [os.path.dirname(p) for p in glob.glob(os.path.expanduser("~") + "/**/" + PAGE, recursive=True)]
    roots = [r for r in found if "backup" not in r and os.path.basename(r) not in ("en", "ka")
             and os.path.exists(os.path.join(r, "index.html"))]
    if len(roots) != 1:
        sys.exit("STOP: site folder not determined: %s" % roots)
    root = roots[0]
print("site", root)
PAIRS = [("$88 600", "$92 000"), ("$88,600", "$92,000"), ('"price": 88600', '"price": 92000'),
         ("$1 780", "$1 850"), ("$1,780", "$1,850"), ("≈ $510", "≈ $530")]
card = re.compile(r"<article\b(?:(?!</article>).)*</article>", re.S)

def sub(t):
    for a, b in PAIRS:
        t = t.replace(a, b)
    return t

backup = os.path.expanduser("~/backup-price-eliava32-" + time.strftime("%Y%m%d-%H%M%S"))
total = 0
for d in ("", "en", "ka"):
    for f in sorted(glob.glob(os.path.join(root, d, "*.html"))):
        old = open(f, encoding="utf-8").read()
        if os.path.basename(f) == PAGE:
            new = sub(old)
        else:
            new = card.sub(lambda m: sub(m.group(0)) if PAGE in m.group(0) else m.group(0), old)
        if new != old:
            rel = os.path.relpath(f, root)
            dst = os.path.join(backup, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(f, dst)
            open(f, "w", encoding="utf-8").write(new)
            total += 1
            print("changed", rel)
print("files", total, "backup", backup)
print("OK" if total else "nothing to change")
