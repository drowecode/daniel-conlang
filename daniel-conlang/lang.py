"""Corpus generator and statistics for the Daniel conlang (CMSI 3801 term project).

Run:  python3 lang.py
Needs only the Python 3 standard library. The random seed is fixed, so every run
prints the same numbers that appear in the report.
"""
import random, math, json, collections, re
random.seed(3801)
SOFT={'p':'w','b':'w','t':'s','d':'dh','k':'h','g':'y'}
def R(s): return s.split('-')
NOUNS=[ # root, gloss, animate, weight
('d-n-l','person, Daniel',1,30),('m-k-r','outsider',1,5),('ly-b-n','novice',1,3),
('g-l-m','face',0,6),('h-b-r','mirror',0,4),('k-b-n','lodge',0,5),('l-k-m','food',0,4),
('sh-m-r','water',0,3.5),('b-s-l','fire',0,3),('t-r-n','path',0,3),('r-s-n','word, speech',0,2.5),
('ny-k-l','name',0,2),('p-d-m','hand',0,2),('n-g-l','night',0,1.5),('y-s-r','sun, day',0,1.5)]
VERBS=[ # root, gloss, valence, weight
('s-l-m','see',2,10),('k-r-n','go, leave',1,8),('p-t-r','say, speak',2,6),('b-r-n','come, arrive',1,5),
('k-s-m','be handsome',1,5),('g-d-m','give',3,4),('sh-l-n','admire',2,4),('t-k-l','eat',2,3),
('d-h-m','know',2,3),('n-b-r','stay, be at',1,3),('r-k-n','judge, vouch for',2,2.5),('y-b-l','carry',2,2),
('w-s-r','wash',2,1.5),('h-l-m','sleep',1,1.5),('l-d-r','be big',1,1),('n-s-m','be old',1,1)]
NT={'sg':'{0}a{1}ie{2}','pl':'{0}a{1}aa{2}','dim':'{0}i{1}i{2}','aug':'{0}a{1}a{2}'}
VT={'near':'{0}e{1}i{2}','far':'{0}o{1}a{2}'}
def noun(root,form='sg',obv=False):
    c=R(root)
    if obv and c[0] in SOFT: c=[SOFT[c[0]]]+c[1:]
    return NT[form].format(*c)
def verb(root,t): return VT[t].format(*R(root))
def wc(items): return random.choices(items,weights=[x[-1] for x in items])[0]
class Ctx:
    def __init__(s): s.prox=False
def np(ctx,animate=None,depth=0):
    pool=[n for n in NOUNS if animate is None or n[2]==animate]
    n=wc(pool)
    form=random.choices(['sg','pl','dim','aug'],[70,15,10,5])[0]
    obv=False
    if n[2]:
        obv=ctx.prox; ctx.prox=True
    out=[noun(n[0],form,obv)]
    r=random.random()
    if depth<2:
        if r<0.08: out+=['ya']+np(ctx,None,depth+1)
        elif r<0.18: out+=relc(ctx,depth+1)
    return out
def args(ctx,val,depth):
    o=[]
    if val>=2: o+=np(ctx,None,depth)
    if val==3: o+=np(ctx,1,depth)
    return o
def pp(ctx,depth): return ['su']+np(ctx,0,depth+1)
def relc(ctx,depth):
    v=wc(VERBS); t=random.choice(['near','far'])
    o=['ke',verb(v[0],t)]+args(ctx,v[2],depth)
    if random.random()<0.15: o+=pp(ctx,depth)
    return o+['ko']
def clause(ctx,second=False):
    v=wc(VERBS); t=random.choices(['near','far'],[45,55])[0]
    o=[]
    if random.random()<0.1: o.append('ma')
    o.append(verb(v[0],t))
    r=random.random()
    if second and ctx.prox and r<0.6: o.append(random.choices(['da','dha'],[65,35])[0])
    elif r<0.12 and not second: o.append('na')
    elif r<0.17 and not second: o.append('le')
    else: o+=np(ctx,1,0)
    o+=args(ctx,v[2],0)
    if random.random()<0.2: o+=pp(ctx,0)
    return o
def sentence():
    ctx=Ctx(); o=clause(ctx)
    if random.random()<0.25: o+=['o']+clause(ctx,True)
    o.append(random.choices(['i','dan','el','ha'],[50,30,15,5])[0])
    return o
corpus=[sentence() for _ in range(5000)]
words=[w for s in corpus for w in s]
fc=collections.Counter(words)
print('sentences',len(corpus),'tokens',len(words),'types',len(fc),'mean len',round(len(words)/len(corpus),2))
print('sample:'); [print('  ',' '.join(s)) for s in corpus[:8]]
top=fc.most_common()
print('top 15:',[(w,c,round(100*c/len(words),1)) for w,c in top[:15]])
xs=[math.log(i+1) for i in range(len(top))]; ys=[math.log(c) for _,c in top]
n=len(xs);mx=sum(xs)/n;my=sum(ys)/n
slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
print('zipf slope',round(slope,2))
DG=['aa','ny','ly','sh','dh']
def phon(w): return re.findall('aa|ny|ly|sh|dh|.',w)
def bandlen(a,b):
    ws=top[a:b]; return round(sum(len(phon(w))*c for w,c in ws)/sum(c for w,c in ws),2)
def bandlen_forms(a,b):
    ws=top[a:b]; return round(sum(len(phon(w)) for w,c in ws)/len(ws),2)
print('mean phonemes per word form (each form counted once): 1-10',bandlen_forms(0,10),'11-50',bandlen_forms(10,50),'51+',bandlen_forms(50,len(top)))
print('mean phonemes per word token (weighted by frequency): 1-10',bandlen(0,10),'11-50',bandlen(10,50),'51+',bandlen(50,len(top)))
print('top10 share',round(100*sum(c for _,c in top[:10])/len(words),1))
pc=collections.Counter(p for w in words for p in phon(w))
tot=sum(pc.values())
print('phonemes:',[(p,round(100*c/tot,1)) for p,c in pc.most_common()])
cons=[p for p in pc if p not in 'aeiou' and p!='aa']; ctot=sum(pc[p] for p in cons)
print('consonant share d,n,l:',round(100*sum(pc[p] for p in ['d','n','l'])/ctot,1))
print('consonant share coronal (t d n l r s dh):',round(100*sum(pc[p] for p in ['t','d','n','l','r','s','dh'])/ctot,1))
dn=sum(c for w,c in fc.items() if re.fullmatch('(d|dh)(anie|anaa|ini|ana)l',w))
print('D-N-L noun forms share of tokens',round(100*dn/len(words),1), 'incl da/dha/dan', round(100*(dn+fc['da']+fc['dha']+fc['dan'])/len(words),1))
# BPE
vocab={tuple(w)+('_',):c for w,c in fc.items()}
merges=[]
for _ in range(60):
    pairs=collections.Counter()
    for sy,c in vocab.items():
        for a,b in zip(sy,sy[1:]): pairs[(a,b)]+=c
    if not pairs: break
    best=max(pairs,key=pairs.get); merges.append(best)
    nv={}
    for sy,c in vocab.items():
        out=[];i=0
        while i<len(sy):
            if i<len(sy)-1 and (sy[i],sy[i+1])==best: out.append(sy[i]+sy[i+1]); i+=2
            else: out.append(sy[i]); i+=1
        nv[tuple(out)]=c
    vocab=nv
print('first 20 merges:',[a+'+'+b for a,b in merges[:20]])
def tok(w):
    sy=list(w)+['_']
    for a,b in merges:
        i=0;out=[]
        while i<len(sy):
            if i<len(sy)-1 and sy[i]==a and sy[i+1]==b: out.append(a+b); i+=2
            else: out.append(sy[i]); i+=1
        sy=out
    return sy
long="koran daniel ke solam makier ke yobal basiel ko ko o berin dha su kabien ya dhaniel dan"
print('tokenization (60 merges):',' | '.join(' '.join(tok(w)) for w in long.split()))
rare="wosar lyabien nyakiel ya makaar el"
print('rare words:',' | '.join(' '.join(tok(w)) for w in rare.split()))
print(len(long.split()),'words ->',sum(len(tok(w)) for w in long.split()),'tokens')
