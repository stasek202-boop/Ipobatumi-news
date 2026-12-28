import os, sys, glob, subprocess, urllib.request, tempfile
PAGE='kvartira-angisa-78-batumi-49-m2.html'
found=[os.path.dirname(p) for p in glob.glob(os.path.expanduser('~')+'/**/'+PAGE, recursive=True)]
roots=[r for r in found if 'backup' not in r and os.path.basename(r) not in ('en','ka') and os.path.exists(os.path.join(r,'index.html'))]
if len(roots)!=1: sys.exit('STOP: site folder not determined: %s'%roots)
base='https://raw.githubusercontent.com/stasek202-boop/Ipobatumi-news/main/deploy/'
tmp=tempfile.mkdtemp()
for f in ('add-himshiashvili.py','2026-12-28-himshiashvili.zip'): urllib.request.urlretrieve(base+f, os.path.join(tmp,f))
subprocess.check_call([sys.executable, os.path.join(tmp,'add-himshiashvili.py'), roots[0], os.path.join(tmp,'2026-12-28-himshiashvili.zip')])
