import json,os,re
F=re.findall
P=r'[^\W_]+'
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
M={'happy':'yay wonderful delighted celebrate glad sunshine','sad':'sorry hug comfort gentle tissues heart','tired':'rest nap cozy recharge cheer pillow','anxious':'breathe steady safe calm slowly grounded','angry':'vent unfair fuming rant frustrating steam','excited':'thrilling buzzing woohoo eager ecstatic hype','lonely':'company together friend beside alone visit','bored':'game puzzle adventure explore riddle quest'}
def N(s):return[w for w in F(P,s)if w!='I'and w[:1].isupper()]
for f in os.listdir(I):
 d=json.load(open(I+'/'+f));m=d['message'];h=d['history'];u=[x[6:]for x in h if x[:6]=='user: '];g=[x[11:]for x in h if x[:11]=='companion: '];s={w.lower()for w in F(P,m)if len(w)>2};r=[]
 for x in u:
  if any(len(w)>2 and w.lower()in s for w in F(P,x)):
   for n in N(x):
    if n not in r:r.append(n)
 L=M.get(d['mood'],'yay wonderful delighted celebrate glad sunshine').split()
 def R(i):
  w=L[i];return'Oh '+d['name']+', '+w+('! I remember '+', '.join(r)+'.'if r else ', tell me more.')
 t=R(0);i=0
 while g and[w.lower()for w in F(P,t)]==[w.lower()for w in F(P,g[-1])]:
  i+=1;t=R(i)
 open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':list(dict.fromkeys(N(m)))}))
