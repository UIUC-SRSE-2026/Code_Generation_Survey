"""Reproducible coverage audit of the survey corpus against OpenAlex.

Why OpenAlex: arXiv's search_query endpoint is not reachable from this
environment (id_list is), and Semantic Scholar returns 429 without a key --
the same unavailability the review reports in Section 2.5. OpenAlex indexes
arXiv preprints and peer-reviewed venues together, which is what a coverage
audit needs. Queries and cutoff are recorded in the output verbatim.
"""
import json,re,sys,time,html,urllib.parse,os
S=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,S)
from netutil import fetch,Pacer,Unavailable

CUTOFF='2026-12-05'; FROM='2021-01-01'
PACE=Pacer(1.1)
BASE='https://api.openalex.org/works'

QUERIES={
 'Q1':'(diffusion) AND ("code generation" OR "program synthesis" OR "source code")',
 'Q2':'("discrete diffusion" OR "masked diffusion" OR "absorbing state diffusion")',
 'Q3':'("diffusion language model" OR "diffusion large language model")',
 'Q4':'("non-autoregressive" OR "nonautoregressive") AND (code OR program)',
 'Q5':'("infilling" OR "fill-in-the-middle") AND code',
 'Q6':'("iterative refinement" OR denoising) AND ("code generation" OR "program repair")',
 'Q7':'("any-order" OR "arbitrary order") AND (generation OR decoding) AND code',
}

MAXPAGE=12   # 200/page; a query needing more is recorded as truncated

def run(q):
    """Offset paging. Cursor paging now needs an API key, which would mean
    sending the user's email to a third party; offset paging does not."""
    got={}; total=None; truncated=False
    for page in range(1,MAXPAGE+1):
        url=('%s?filter=title_and_abstract.search:%s,from_publication_date:%s,'
             'to_publication_date:%s&per-page=200&page=%d&mailto=research@example.org'
             %(BASE,urllib.parse.quote(q),FROM,CUTOFF,page))
        try: body=fetch(url,pacer=PACE,tries=4,base=6)
        except Unavailable as ex:
            print('  UNAVAILABLE p%d %s'%(page,str(ex)[:70]),flush=True)
            return got,False,total,truncated
        if body is None: break
        d=json.loads(body)
        total=d.get('meta',{}).get('count')
        res=d.get('results',[])
        for w in res:
            wid=w['id'].rsplit('/',1)[-1]
            loc=(w.get('primary_location') or {}); src=(loc.get('source') or {})
            ids=w.get('ids',{}); arx=''
            for cand in (ids.get('doi',''),(loc.get('landing_page_url') or ''),
                         (w.get('best_oa_location') or {}).get('landing_page_url') or ''):
                m=re.search(r'(\d{4}\.\d{4,5})',cand or '')
                if m: arx=m.group(1); break
            got[wid]=dict(openalex=wid,title=w.get('display_name') or '',
                year=w.get('publication_year'),date=w.get('publication_date'),
                doi=(ids.get('doi') or '').replace('https://doi.org/',''),
                arxiv=arx, venue=src.get('display_name') or '',
                type=w.get('type') or '', cites=w.get('cited_by_count',0),
                oa_url=(w.get('best_oa_location') or {}).get('landing_page_url') or '')
        if len(res)<200: break
        if page==MAXPAGE and total and total>MAXPAGE*200: truncated=True
    return got,True,total,truncated

results={}; ok={}
TOTALS={}; TRUNC={}
for name,q in QUERIES.items():
    for attempt in range(3):
        g,complete,total,trunc=run(q)
        if complete: break
        print('  retrying %s (attempt %d)'%(name,attempt+2),flush=True); time.sleep(25)
    results[name]=g; ok[name]=complete; TOTALS[name]=total; TRUNC[name]=trunc
    print(name,'retrieved',len(g),'of',total,
          'complete' if complete else 'INCOMPLETE','TRUNCATED' if trunc else '',flush=True)

uni={}
for name,g in results.items():
    for k,v in g.items():
        if k in uni: uni[k]['hit_by'].append(name)
        else: v['hit_by']=[name]; uni[k]=v
print('union unique:',len(uni),flush=True)

bib=json.load(open(S+'/bib_index.json'))
def norm(t):
    t=re.sub(r'[\{\}\$\\]','',html.unescape(t or ''))
    return re.sub(r'[^a-z0-9]+',' ',t.lower()).strip()
have_ids=set(); have_dois=set(); have_titles={}
for k,e in bib.items():
    for fld in (e.get('arxiv'),e.get('eprint'),e.get('url'),e.get('doi')):
        if fld:
            m=re.search(r'(\d{4}\.\d{4,5})',fld)
            if m: have_ids.add(m.group(1))
    if e['doi']: have_dois.add(e['doi'].lower().replace('https://doi.org/','').replace('10.48550/arxiv.','ARX:'))
    have_titles[norm(e['title'])]=k
def sim(a,b):
    A,B=set(a.split()),set(b.split())
    return len(A&B)/max(len(A),len(B)) if A and B else 0
missing=[]
for wid,e in uni.items():
    if e['arxiv'] and e['arxiv'] in have_ids: continue
    dn=(e['doi'] or '').lower()
    if dn and dn in have_dois: continue
    nt=norm(e['title']); best=(0,None)
    for ht,k in have_titles.items():
        s=sim(nt,ht)
        if s>best[0]: best=(s,k)
    if best[0]>=0.82: continue
    e=dict(e); e['nearest_in_bib']=best[1]; e['nearest_sim']=round(best[0],2)
    missing.append(e)
missing.sort(key=lambda r:(-(r['cites'] or 0), r['date'] or ''))
json.dump(dict(source='OpenAlex',cutoff=CUTOFF,from_date=FROM,queries=QUERIES,
  queries_complete=ok,query_total_hits=TOTALS,query_truncated=TRUNC,
  per_query_retrieved={k:len(v) for k,v in results.items()},
  union_unique=len(uni),matched_to_corpus=len(uni)-len(missing),
  not_in_corpus=len(missing),records=missing),
  open(S+'/coverage_openalex.json','w'),indent=1)
print('NOT IN CORPUS:',len(missing))
print('top 25 by citation count:')
for r in missing[:25]:
    print('  %5d  %s  %-11s %s'%(r['cites'],r['date'] or '?',(r['arxiv'] or r['type'])[:11],r['title'][:88]))
