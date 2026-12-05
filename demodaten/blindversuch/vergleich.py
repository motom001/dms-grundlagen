import json,yaml,re,os,sys,glob,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
orgs=yaml.safe_load(open(R+'/gemeinsam/organisationen.yaml'))
pers=yaml.safe_load(open(R+'/gemeinsam/personen.yaml'))
mine={o['datei']:o for o in map(json.loads,open(R+'/blindversuch/claude-2026-12-01.jsonl'))}
def kopf(p):
    t=open(p,encoding='utf-8').read(); return yaml.safe_load(re.split(r'^---\s*$',t,flags=re.M)[1])
ll={}
def lebenslauf(d):
    if d not in ll:
        y=yaml.safe_load(open(d+'/lebenslauf.yaml'))
        ll[d]={m['schluessel']:m for m in y.get('mappen',[])}
    return ll[d]
def norm(s): return re.sub(r'[^a-z0-9äöüß]','',str(s).lower())
def toks(s): return {t for t in re.findall(r'[a-zäöüß0-9]+',str(s).lower()) if len(t)>2 and t not in('gmbh','und','der','die','des','für','e.k','ag','kg','mbh','frau','herr')}
def absname(k):
    if k in orgs: return orgs[k]['name']
    if k in pers: return pers[k]['name']
    return k
def abs_ok(exp,got):
    if not got: return False
    a,b=norm(exp),norm(got)
    if a and (a in b or b in a): return True
    ta,tb=toks(exp),toks(got)
    return bool(ta) and len(ta&tb)/len(ta)>=0.5
def flat(v):
    if isinstance(v,dict):
        if 'betrag' in v: return [v['betrag']]
        if 'beispiel' in v: return []  # Verweis, kein Feldwert
        if 'vorgabe' in v: return [v['vorgabe']]
        if 'wert' in v: return [v['wert']]
        r=[]; [r.extend(flat(x)) for x in v.values()]; return r
    if isinstance(v,list):
        r=[]; [r.extend(flat(x)) for x in v]; return r
    return [v]
def nv(x):
    s=str(x).strip().lower()
    m=re.fullmatch(r'-?[\d.,]+',s.replace(' ','').replace('€','').replace('eur',''))
    if m:
        t=m.group(0)
        if ',' in t: t=t.replace('.','').replace(',','.')
        try: return ('n',round(abs(float(t)),2))
        except: pass
    m=re.fullmatch(r'(\d{1,2})\.(\d{1,2})\.(\d{4})',s)
    if m: return ('s',f'{m[3]}-{int(m[2]):02d}-{int(m[1]):02d}')
    return ('s',norm(s))
def feld_ok(exp,vals):
    e=nv(exp)
    for v in vals:
        g=nv(v)
        if e==g: return True
        if e[0]=='s' and g[0]=='s' and len(e[1])>=4 and (e[1] in g[1] or g[1] in e[1]): return True
    return False
st=collections.defaultdict(lambda: collections.Counter())
fehler=[]
for f,o in sorted(mine.items()):
    md=R+'/'+os.path.splitext(f)[0]+'.md'
    k=kopf(md); d=os.path.dirname(md); E=k['erwartung']
    pers_=f.split('/')[0] if not f.startswith('extern') else 'extern'
    groups=['gesamt','form:'+k['form'],'persona:'+pers_,'seltenheit:'+k.get('seltenheit','?')]
    if E['mappe']=='keine':
        ok=o['typ']=='keine'
        for g in groups: st[g]['keine_n']+=1; st[g]['keine_ok']+=ok
        if not ok: fehler.append((f,'keine',o['typ']))
        continue
    m=lebenslauf(d).get(E['mappe'])
    if not m: print('?? mappe',f,E['mappe'],file=sys.stderr); continue
    et=m['typ']; ok=et==o['typ']
    if not ok: fehler.append((f,et,o['typ']))
    en=absname(k['absender']); aok=abs_ok(en,o['absender'])
    if not aok: fehler.append((f,'ABS '+en,o['absender']))
    vals=list(o['felder'].values())+[o['mappe']]
    fn=fo=0
    for mk,fs in (E.get('felder') or {}).items():
        for fk,fv in (fs or {}).items():
            for x in flat(fv):
                if x is None or x=='' : continue
                fn+=1; r=feld_ok(x,vals); fo+=r
                if not r: fehler.append((f,'FELD '+fk,str(x)))
    for g in groups:
        c=st[g]; c['typ_n']+=1; c['typ_ok']+=ok; c['abs_n']+=1; c['abs_ok']+=aok; c['f_n']+=fn; c['f_ok']+=fo
def p(a,b): return f'{100*a/b:.0f} % ({a}/{b})' if b else '–'
for g in sorted(st,key=lambda g:(g!='gesamt',g)):
    c=st[g]; print(f"{g:24} Typ {p(c['typ_ok'],c['typ_n']):18} Abs {p(c['abs_ok'],c['abs_n']):18} Felder {p(c['f_ok'],c['f_n']):20} keine {p(c['keine_ok'],c['keine_n'])}")
json.dump(fehler,open('/tmp/fehler.json','w'),ensure_ascii=False,indent=0)
