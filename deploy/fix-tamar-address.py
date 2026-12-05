import glob, os, sys, shutil, time
root = sys.argv[1]
pairs = [
 ("ул. Тамар Мепе, 22", "Махинджаури, ул. Тамар Мепе, 22а"),
 ("Батуми · Тамар Мепе · ", "Батуми · Махинджаури · "),
 ("22 Tamar Mepe Street", "22a Tamar Mepe Street, Makhinjauri"),
 ("22 Tamar Mepe St ·", "22a Tamar Mepe St, Makhinjauri ·"),
 ("Batumi · Tamar Mepe · ", "Batumi · Makhinjauri · "),
 ("თამარ მეფის გამზ. 22", "მახინჯაური, თამარ მეფის გამზ. 22ა"),
 ("ბათუმი · თამარ მეფე · ", "ბათუმი · მახინჯაური · "),
]
backup = os.path.expanduser("~/backup-address-" + time.strftime("%Y%m%d-%H%M%S"))
for d in ("", "en", "ka"):
    for f in glob.glob(os.path.join(root, d, "*.html")):
        old = open(f, encoding="utf-8").read()
        new = old
        for a, b in pairs:
            if b not in new:
                new = new.replace(a, b)
        if new != old:
            dst = os.path.join(backup, d)
            os.makedirs(dst, exist_ok=True)
            shutil.copy2(f, dst)
            open(f, "w", encoding="utf-8").write(new)
            print("changed", os.path.relpath(f, root))
print("backup", backup)
