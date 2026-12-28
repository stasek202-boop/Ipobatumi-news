import os, shutil, time
p='/var/www/s233605/data/www/ipobatumi.ru/index.html'
t=open(p,encoding='utf-8').read()
mark='["assets/img/angisa78-49-cover.webp",'
new='["assets/img/himshiashvili20-71-cover.webp","kvartira-himshiashvili-20-batumi-71-m2.html","ул. Химшиашвили, 20 · 3 этаж","Квартира 2+1, 71,5 м² с террасой","$132 000","760"],'
if new in t: print('already there')
else:
    assert t.count(mark)==1, t.count(mark)
    bk=os.path.expanduser('~/backup-himshiashvili-list-'+time.strftime('%Y%m%d-%H%M%S')+'.html'); shutil.copy2(p,bk)
    open(p,'w',encoding='utf-8').write(t.replace(mark,new+mark)); print('OK, backup',bk)
