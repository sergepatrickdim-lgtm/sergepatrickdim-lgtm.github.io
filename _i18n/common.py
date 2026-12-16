import re, html
ATTR_RE=re.compile(r'\b(alt|aria-label|title|data-cap|placeholder)="([^"]*)"')
META_RE=re.compile(r'(<meta (?:name="description"|property="og:(?:title|description|image:alt)") content=")([^"]*)(")')
TITLE_RE=re.compile(r'(<title>)([^<]*)(</title>)')
def split_regions(s):
    # yields (is_code, chunk); code = script/style blocks
    out=[];pos=0
    for m in re.finditer(r'<(script|style)\b.*?</\1>',s,re.S):
        out.append((False,s[pos:m.start()])); out.append((True,m.group(0))); pos=m.end()
    out.append((False,s[pos:])); return out
def keys(s):
    ks=[]
    def add(k):
        k=k.strip()
        if k and re.search(r'[A-Za-z]',k) and k not in ks: ks.append(k)
    for m in TITLE_RE.finditer(s): add(html.unescape(m.group(2)))
    for m in META_RE.finditer(s): add(html.unescape(m.group(2)))
    for code,ch in split_regions(s):
        if code: continue
        body=ch
        for m in ATTR_RE.finditer(body): add(html.unescape(m.group(2)))
        for m in re.finditer(r'>([^<]+)<',body): add(html.unescape(m.group(1)))
    return ks
def apply(s,T,missing):
    def tr(raw,attr=False):
        k=html.unescape(raw).strip()
        if not k or not re.search(r'[A-Za-z]',k): return raw
        if k not in T: missing.add(k); return raw
        lead=raw[:len(raw)-len(raw.lstrip())]; trail=raw[len(raw.rstrip()):]
        return lead+html.escape(T[k],quote=attr)+trail
    s=TITLE_RE.sub(lambda m:m.group(1)+tr(m.group(2))+m.group(3),s)
    s=META_RE.sub(lambda m:m.group(1)+tr(m.group(2),True)+m.group(3),s)
    out=[]
    for code,ch in split_regions(s):
        if code: out.append(ch); continue
        ch=ATTR_RE.sub(lambda m:f'{m.group(1)}="{tr(m.group(2),True)}"',ch)
        ch=re.sub(r'>([^<]+)<',lambda m:'>'+tr(m.group(1))+'<',ch)
        out.append(ch)
    return ''.join(out)
