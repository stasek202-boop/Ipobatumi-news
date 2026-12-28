# add object Himshiashvili 20: pages + images from zip, cards into lists, sitemap. args: webroot zip
import os, re, sys, shutil, time, zipfile
root, ZIP = sys.argv[1], sys.argv[2]
SLUG='kvartira-himshiashvili-20-batumi-71-m2.html'; PRE='himshiashvili20-71'
OLD='kvartira-angisa-78-batumi-49-m2.html'
L={'':('ул. Химшиашвили, 20 · 3 этаж','Квартира 2+1, 71,5 м² с террасой','$132 000'),
   'en':('Batumi, 20 Khimshiashvili Street · 3rd floor','2+1 apartment, 71.5 m² with a terrace','$132,000'),
   'ka':('ბათუმი, ხიმშიაშვილის ქ. 20 · მე-3 სართული','ბინა 2+1, 71,5 მ² ტერასით','$132 000')}
card=re.compile(r'<article\b(?:(?!</article>).)*</article>',re.S)
def make(b,d):
    span,h4,price=L[d]
    b=b.replace(OLD,SLUG).replace('angisa78-49-cover.webp',PRE+'-cover.webp')
    b=re.sub(r'(<img [^>]*alt=")[^"]*(")',lambda m:m[1]+h4+m[2],b,count=1)
    if '<span style="font-size:13px' in b: b=re.sub(r'(<span style="font-size:13px[^"]*">).*?(</span>)',lambda m:m[1]+span+m[2],b,count=1,flags=re.S)
    else: b=re.sub(r'<small>.*?</small>',lambda m:'<small>'+span+'</small>',b,count=1,flags=re.S)
    b=re.sub(r'(<h4[^>]*>).*?(</h4>)',lambda m:m[1]+h4+m[2],b,count=1,flags=re.S)
    b,n=re.subn(r'\$85[  ,]?000',price,b)
    assert n>=1,('price not found',b)
    b=re.sub(r'≈ \$490',"≈ $760",b)
    low=b.lower()
    for bad in ('angisa','ангис','ანგის','85 000','85,000','85000','49 м','49 m','49 მ'):
        assert bad not in low,(bad,b)
    return b
edits={}
for d in L:
    for name in ('index.html','investicii-batumi.html'):
        rel=os.path.join(d,name); text=open(os.path.join(root,rel),encoding='utf-8').read()
        if SLUG in text: continue
        found=[m for m in card.finditer(text) if OLD in m[0]]
        if not found and name!='index.html': print('no card list in',rel); continue
        assert found,('no template card',rel)
        for m in reversed(found): text=text[:m.start()]+make(m[0],d)+'\n'+text[m.start():]
        edits[rel]=(text,len(found))
sm=open(os.path.join(root,'sitemap.xml'),encoding='utf-8').read()
if SLUG not in sm:
    add=''.join('<url><loc>https://ipobatumi.ru/%s%s</loc><lastmod>2026-12-28</lastmod></url>\n'%(p,SLUG) for p in ('','en/','ka/'))
    edits['sitemap.xml']=(sm.replace('</urlset>',add+'</urlset>'),3)
z=zipfile.ZipFile(ZIP)
for n in z.namelist():
    if n.endswith('/'): continue
    assert '..' not in n and (os.path.basename(n)==SLUG or os.path.basename(n).startswith((PRE,'og-'+PRE))),n
    p=os.path.join(root,n); os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,'wb').write(z.read(n)); os.chmod(p,0o644)
bk=os.path.expanduser('~/backup-himshiashvili-'+time.strftime('%Y%m%d-%H%M%S'))
for rel,(text,n) in edits.items():
    dst=os.path.join(bk,rel); os.makedirs(os.path.dirname(dst),exist_ok=True); shutil.copy2(os.path.join(root,rel),dst)
    open(os.path.join(root,rel),'w',encoding='utf-8').write(text); print('updated',rel,n)
print('OK, backup',bk)
