#!/usr/bin/env python3
# install the restyled Russian main page; run inside the web root
import re,os,sys,shutil,time
here=os.path.dirname(os.path.abspath(__file__))
body=open(os.path.join(here,'body.html'),encoding='utf-8').read()
css=open(os.path.join(here,'style.css'),encoding='utf-8').read()
old=open('index.html',encoding='utf-8').read()
head=re.search(r'<head[^>]*>(.*?)</head>',old,re.S|re.I).group(1)
head=re.sub(r'<style[^>]*>.*?</style>\s*','',head,flags=re.S)
head=re.sub(r'<link[^>]*ny2027\.css[^>]*>\s*','',head)
head=re.sub(r'<script[^>]*ny2027\.js[^>]*></script>\s*','',head)
need=set(re.findall(r'assets/[\w./-]+\.(?:webp|svg|woff2)',body+css))-{'assets/fir.svg'}
miss=sorted(p for p in need if not os.path.exists(p))
if miss: sys.exit('MISSING FILES, nothing changed: '+', '.join(miss))
bk='backup-restyle-'+time.strftime('%Y%m%d-%H%M%S'); os.mkdir(bk); shutil.copy2('index.html',bk+'/index.html')
shutil.copy(os.path.join(here,'fir.svg'),'assets/fir.svg'); os.chmod('assets/fir.svg',0o644)
new='<!doctype html>\n<html lang="ru">\n<head>'+head+'<style>\n'+css+'\n</style>\n</head>\n<body>\n'+body+'</body>\n</html>\n'
open('index.html.new','w',encoding='utf-8').write(new)
shutil.copymode('index.html','index.html.new'); os.replace('index.html.new','index.html')
print('OK installed, backup:',bk,'size',len(new))
