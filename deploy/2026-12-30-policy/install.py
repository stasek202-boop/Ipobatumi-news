#!/usr/bin/env python3
# New privacy policy + consent (ru/en/ka), consent checkbox separated from the policy link. Run in web root; --apply writes.
import os,re,sys,shutil,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from texts import POL,CON,DATE
APPLY='--apply' in sys.argv
NOTE={'ru':('Даю <a href="soglasie-na-obrabotku-dannyh.html" target="_blank">согласие на обработку персональных данных</a>','Как обрабатываются данные — в <a href="politika-konfidencialnosti.html" target="_blank">политике конфиденциальности</a>.'),
 'en':('I give <a href="soglasie-na-obrabotku-dannyh.html" target="_blank">consent to the processing of my personal data</a>','How we handle data: <a href="politika-konfidencialnosti.html" target="_blank">privacy policy</a>.'),
 'ka':('ვეთანხმები <a href="soglasie-na-obrabotku-dannyh.html" target="_blank">პერსონალური მონაცემების დამუშავებას</a>','როგორ ვამუშავებთ მონაცემებს: <a href="politika-konfidencialnosti.html" target="_blank">კონფიდენციალურობის პოლიტიკა</a>.')}
bk='backup-policy-'+time.strftime('%Y%m%d-%H%M%S'); n=0; boxes=0; docs=0; errors=[]
def write(p,old,new):
    global n
    if new==old: return
    n+=1
    if APPLY:
        b=os.path.join(bk,p); os.makedirs(os.path.dirname(b),exist_ok=True); shutil.copy2(p,b)
        open(p+'.new','w',encoding='utf-8').write(new); shutil.copymode(p,p+'.new'); os.replace(p+'.new',p)
for d,ds,fs in os.walk('.'):
    ds[:]=[x for x in ds if not x.startswith(('backup','.')) and x!='leads']
    for f in fs:
        p=os.path.join(d,f)
        if not (f.endswith('.html') or p=='./send.php'): continue
        old=open(p,encoding='utf-8').read(); s=old
        if p=='./send.php':
            s=s.replace('редакции от 17.11.2026','редакции от 30.12.2026'); write(p,old,s); continue
        m=re.search(r'<html[^>]*\blang="(\w\w)',s); L=m.group(1) if m and m.group(1) in NOTE else 'ru'
        T=POL if f=='politika-konfidencialnosti.html' else CON if f=='soglasie-na-obrabotku-dannyh.html' else None
        if T:
            s,k=re.subn(r'(<div class="prose">).*?(</div>\s*</div>\s*</section>)',lambda m:m.group(1)+T[L]+m.group(2),s,count=1,flags=re.S)
            s,k2=re.subn(r'(<p class="lead">).*?(</p>)',lambda m:m.group(1)+DATE[L]+m.group(2),s,count=1,flags=re.S)
            if k and k2: docs+=1
            else: errors.append(p)
        def box(m):
            global boxes
            boxes+=1
            return (m.group(1)+'<span>'+NOTE[L][0]+'</span></label>'
                    '<p class="consent-note" style="grid-column:1 / -1;margin:0;font-size:12px;line-height:1.5;opacity:.75">'+NOTE[L][1]+'</p>')
        s=re.sub(r'(<label\b[^>]*>\s*<input\b[^>]*name="consent"[^>]*>\s*)<span>(?:(?!</span>).)*?politika-konfidencialnosti(?:(?!</span>).)*?</span></label>',box,s,flags=re.S)
        write(p,old,s)
print('APPLIED' if APPLY else 'DRY RUN','changed:',n,'documents:',docs,'checkboxes:',boxes,'errors:',errors,'backup:',bk if APPLY else '-')
