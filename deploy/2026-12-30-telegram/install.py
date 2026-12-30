#!/usr/bin/env python3
# Contacts: phone + Telegram only. Forms: Telegram only + @username field. "Write to us" buttons -> Telegram DM.
# Run inside the web root. Without --apply only reports.
import os,re,sys,shutil,time
APPLY='--apply' in sys.argv
TG='https://t.me/SVETLANA_NAZAROVA_LIFE'
T={'ru':dict(write='Написать нам',writetg='Написать нам в Telegram',label='Ваш ник в Telegram (@username)',
    hint='Нет ника? Проверьте в Telegram: Настройки → Конфиденциальность → Номер телефона, что вас можно найти по номеру и вам можно написать.'),
  'en':dict(write='Write to us',writetg='Write to us on Telegram',label='Your Telegram username (@username)',
    hint='No username? In Telegram check Settings → Privacy → Phone Number so that we can find you by your number and message you.'),
  'ka':dict(write='მოგვწერეთ',writetg='მოგვწერეთ Telegram-ში',label='თქვენი Telegram-ის სახელი (@username)',
    hint='სახელი არ გაქვთ? Telegram-ში შეამოწმეთ პარამეტრები → კონფიდენციალურობა → ტელეფონის ნომერი, რომ ნომრით გიპოვოთ და მოგწეროთ.')}
A=r'<a\b[^>]*>(?:(?!</a>).)*?</a>'
def wa(a): return 'https://wa.me/' in a
def href_tg(a): return re.sub(r'https://wa\.me/995551522658',TG,a)

def contacts(block,t):  # .cf-contacts: keep phone, Telegram becomes the main button
    def f(m):
        a=m.group(0)
        if wa(a) or 'mailto:' in a: return ''
        if TG in a:
            a=re.sub(r'\s(class|style)="[^"]*"','',a)
            a=a.replace('<a ','<a class="cf-wide" style="justify-content:center;background:#D4B27A;border-color:#D4B27A;color:#0A1730;font-weight:700" ',1)
            a=a.replace('<span>Telegram</span>','<span>'+t['writetg']+'</span>')
            a=a.replace('<svg','<svg style="color:#0A1730"',1)
        return a
    return re.sub(A,f,block,flags=re.S)

def footer(block):
    return re.sub(A,lambda m:'' if (wa(m.group(0)) or 'mailto:' in m.group(0)) else m.group(0),block,flags=re.S)

def field(t,cls,style=''):
    return ('<input type="hidden" name="messenger" value="Telegram"><label class="%s">%s<input type="text" name="tg" placeholder="@username" autocomplete="off" maxlength="40"%s>'
            '<small style="display:block;font-size:11px;font-weight:400;opacity:.75;line-height:1.35;margin-top:4px">%s</small></label>')%(cls,t['label'],style,t['hint'])

def page(s):
    m=re.search(r'<html[^>]*\blang="(\w\w)',s); t=T.get(m.group(1) if m else 'ru',T['ru'])
    # forms with a messenger select
    s=re.sub(r'<label class="(field|lab)">[^<]*<select name="messenger">.*?</select></label>',lambda m:field(t,m.group(1)),s,flags=re.S)
    # budget form on /en/ /ka/ has no messenger select
    def budget(m):
        f=m.group(0)
        if 'name="budget"' not in f or 'name="tg"' in f: return f
        return re.sub(r'(<label class="field">(?:(?!</label>).)*?name="phone"(?:(?!</label>).)*?</label>)',
            lambda x:x.group(1)+'\n'+field(t,'field',' style="border:0;background:#F4EFE4;color:#0A1730"'),f,count=1,flags=re.S)
    s=re.sub(r'<form\b.*?</form>',budget,s,flags=re.S)
    s=re.sub(r'<div class="cf-contacts">.*?</div>',lambda m:contacts(m.group(0),t),s,flags=re.S)
    s=re.sub(r'<footer\b.*?</footer>',lambda m:footer(m.group(0)),s,flags=re.S)
    # footer-like column with plain WhatsApp link next to the phone
    s=re.sub(r'<a href="https://wa\.me/995551522658"[^>]*>WhatsApp</a>\s*(?=<a href="https://t\.me/SVETLANA)','',s)
    # main page contact column and mobile bar
    s=s.replace('<p style="color:#B9C4D8">WhatsApp · Telegram · 1974s@bk.ru</p>',
        '<a class="btn" href="%s" target="_blank" rel="noopener" style="align-self:flex-start">%s</a>'%(TG,t['writetg']))
    s=s.replace('<a class="btn" href="https://wa.me/995551522658">WhatsApp</a>','<a class="btn" href="%s">%s</a>'%(TG,t['write']))
    if 'class="paths"' in s and 'id="write-top"' not in s:
        s=s.replace('<div class="facts">','<div style="margin-top:1rem"><a id="write-top" class="btn" href="%s" target="_blank" rel="noopener">%s</a></div>\n<div class="facts">'%(TG,t['write']))
    # hero buttons
    s=re.sub(r'(<a\b[^>]*btn-ghost-gold[^>]*>)[^<]*WhatsApp[^<]*(</a>)',lambda m:href_tg(m.group(1))+t['write']+m.group(2),s)
    return common(s)

def common(s):  # html and js
    s=href_tg(s) if False else re.sub(r'https://wa\.me/995551522658(\?text=)',TG+r'\1',s)
    for a,b in [('WhatsApp-ში: +995 551 522 658','Telegram-ში: @SVETLANA_NAZAROVA_LIFE'),('WhatsApp: +995 551 522 658','Telegram: @SVETLANA_NAZAROVA_LIFE'),
        ('Telegram или WhatsApp','Telegram'),('Telegram or WhatsApp','Telegram'),('Telegram-ში ან WhatsApp-ში','Telegram-ში'),('(WhatsApp или Telegram)','(Telegram)'),('(WhatsApp or Telegram)','(Telegram)'),('(WhatsApp ან Telegram)','(Telegram)'),
        ('напишу в удобный мессенджер','напишу в Telegram'),('message you in your preferred messenger','message you on Telegram'),('მოგწერთ სასურველ მესენჯერში','მოგწერთ Telegram-ში'),
        ("v('question')].filter(Boolean)","v('tg') ? 'Telegram: ' + v('tg') : '', v('question')].filter(Boolean)"),
        ("fd.append('question','Интересует: '+el.topic.value);","fd.append('question','Интересует: '+el.topic.value+(el.tg&&el.tg.value.trim()?'. Telegram: '+el.tg.value.trim():''));"),
        ]:
        if a.startswith("v('question')") and "v('tg') ?" in s: continue
        s=s.replace(a,b)
    s=re.sub(r'(assets/site\.js)(\?v=\w+)?(?=")',r'\1?v=tg1',s)
    s=s.replace('ny2027.js?v=1','ny2027.js?v=2')
    return s

def files():
    for d,ds,fs in os.walk('.'):
        ds[:]=[x for x in ds if not x.startswith(('backup','.')) and x not in ('leads',)]
        for f in fs:
            p=os.path.join(d,f)
            if f.endswith('.html') or p in ('./assets/site.js','./assets/ny2027.js'): yield p

bk='backup-telegram-'+time.strftime('%Y%m%d-%H%M%S'); n=0; left={}
for p in files():
    old=open(p,encoding='utf-8').read()
    new=page(old) if p.endswith('.html') else common(old)
    for m in re.finditer(r'wa\.me|WhatsApp',new):
        k=new[max(0,m.start()-40):m.end()+30].replace('\n',' '); left.setdefault(k,[]).append(p)
    if new!=old:
        n+=1
        if APPLY:
            b=os.path.join(bk,p); os.makedirs(os.path.dirname(b),exist_ok=True); shutil.copy2(p,b)
            open(p+'.new','w',encoding='utf-8').write(new); shutil.copymode(p,p+'.new'); os.replace(p+'.new',p)
print('APPLIED' if APPLY else 'DRY RUN','changed files:',n,'backup:',bk if APPLY else '-')
print('WhatsApp mentions left:',sum(map(len,left.values())))
for k,v in sorted(left.items(),key=lambda x:-len(x[1]))[:12]: print(len(v),v[0],'|',k)
