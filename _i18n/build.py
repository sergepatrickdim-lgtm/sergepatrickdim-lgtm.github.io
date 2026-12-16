"""Builds /fr/, /de/, /ru/ from the English index.html.  Run: python3 _i18n/build.py"""
import re, sys, os
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(here); sys.path.insert(0,here)
from common import apply
from tr1 import T1; from tr2 import T2; from tr3 import T3, KEEP; from tr4 import T4
KEEP.add('DevSecOps · Webeet.io')
BASE='https://sergepatrickdim-lgtm.github.io/'
LOC={'fr':'fr_FR','de':'de_DE','ru':'ru_RU'}
src=open(os.path.join(root,'index.html'),encoding='utf-8').read()
BTN={ # current language -> (next, aria-label, title)
 'fr':('de',"FR, français. Passer à l'allemand","Français · Passer à l'allemand"),
 'de':('ru','DE, Deutsch. Zu Russisch wechseln','Deutsch · Zu Russisch wechseln'),
 'ru':('en','RU, русский. Переключить на английский','Русский · Переключить на английский')}
report={}
for i,l in enumerate(['fr','de','ru']):
    T={k:k for k in KEEP}
    for t in T1+T2+T3+T4: T[t[0]]=t[1+i]
    miss=set(); s=apply(src,T,miss); report[l]=sorted(miss)
    nx,al,ti=BTN[l]; href='/' if nx=='en' else f'/{nx}/'
    s,n=re.subn(r'<a class="lang-btn"[^>]*>',f'<a class="lang-btn" href="{href}" hreflang="{nx}" data-next="{nx}" aria-label="{al}" title="{ti}">',s,count=1); assert n==1
    s=s.replace('<span class="lang-code" aria-hidden="true">EN</span>',f'<span class="lang-code" aria-hidden="true">{l.upper()}</span>',1)
    s=s.replace('<html lang="en">',f'<html lang="{l}">',1)
    s=s.replace(f'<link rel="canonical" href="{BASE}">',f'<link rel="canonical" href="{BASE}{l}/">',1)
    s=s.replace(f'<meta property="og:url" content="{BASE}">',f'<meta property="og:url" content="{BASE}{l}/">',1)
    s=s.replace('<meta property="og:locale" content="en_US">',f'<meta property="og:locale" content="{LOC[l]}">',1)
    os.makedirs(os.path.join(root,l),exist_ok=True)
    open(os.path.join(root,l,'index.html'),'w',encoding='utf-8').write(s)
print({k:[x for x in v if 'Switch to' not in x] for k,v in report.items()})
