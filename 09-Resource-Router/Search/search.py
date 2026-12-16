"""Local metadata search. No network, code execution, or resource-body loading."""
import json, re
from urllib.parse import urlsplit
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
INDEXES = [('04-Resource-Bank','Resource-Index.json'),('08-Frontend-Library','Component-Index.json')]

def entries():
    out=[]; ids=set()
    for folder,index in INDEXES:
        data=json.loads((ROOT/folder/index).read_text(encoding='utf-8'))
        if not isinstance(data,list): raise ValueError('Resource index must contain a list: '+index)
        for raw in data:
            if not isinstance(raw,dict): raise ValueError('Invalid resource entry: '+index)
            item=dict(raw)
            for k in ('id','name','category','purpose','status','limitations','source','licence'):
                if not isinstance(item.get(k),str) or not item[k].strip(): raise ValueError('Missing or invalid '+k+' in '+str(item.get('id',index)))
            if not isinstance(item.get('tags'),list) or not all(isinstance(t,str) for t in item['tags']): raise ValueError('Invalid resource tags: '+item['id'])
            if item['category'] not in ('skill','component','asset','website','external-project','template'): raise ValueError('Invalid resource category: '+item['id'])
            if item['category'] in ('website','external-project'):
                url=urlsplit(item['source'])
                if url.scheme!='https' or not url.hostname or url.username or url.password or any(c.isspace() for c in item['source']): raise ValueError('Unsafe external resource URL: '+item['id'])
            if item['id'] in ids: raise ValueError('Duplicate resource ID: '+item['id'])
            ids.add(item['id'])
            for k in ('path','preview'):
                if k in item:
                    rel=Path(item[k]); p=ROOT/folder/rel
                    if rel.is_absolute() or not p.resolve().is_relative_to(ROOT) or not p.is_file() or any(x.is_symlink() for x in (p,*p.parents) if x!=ROOT and x.is_relative_to(ROOT)): raise ValueError('Invalid resource path: '+str(p))
                    item[k]=p.resolve().relative_to(ROOT.resolve()).as_posix()
            out.append(item)
    return out

def words(s):
    tokens=re.findall(r'[a-z0-9]+',s.lower())
    return {('color' if t in {'colour','colours','colors'} else 'center' if t in {'centre','centered','centred','centering','centring'} else t[:-1] if len(t)>4 and t.endswith('s') else t) for t in tokens if t not in {'a','an','the','for','and','of','to','with','in'}}

def search(query, category=None, limit=5):
    if not 1<=limit<=20: raise ValueError('Limit must be 1–20.')
    resources=entries()
    q=words(query)
    if not q: return []
    ranked=[]
    for e in resources:
        if category and e['category']!=category: continue
        n=words(e['name']); t=words(' '.join(e.get('tags',[]))); p=words(e['purpose']); overlap=q & (n|t|p)
        if not overlap: continue
        score=5*len(q&n)+3*len(q&t)+len(q&p)+4*len(overlap)/len(q)
        if e.get('path'): score+=0.5
        ranked.append((score,e['id'],e))
    ranked.sort(key=lambda x:(-x[0],x[1]))
    return [{k:e[k] for k in ('id','name','category','purpose','status','path','preview','source','licence','limitations') if k in e} for _,_,e in ranked[:limit]]
