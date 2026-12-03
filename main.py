import json,os,re
W=re.compile(r'[^\W_]+').findall
t='happy yay wonderful delighted celebrate glad sunshine sad sorry hug comfort gentle tissues heart tired rest nap cozy recharge cheer pillow anxious breathe steady safe calm slowly grounded angry vent unfair fuming rant frustrating steam excited thrilling buzzing woohoo eager ecstatic hype lonely company together friend beside alone visit bored game puzzle adventure explore riddle quest'.split()
M={t[i]:t[i+1:i+7]for i in range(0,56,7)}
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
os.makedirs('/output',exist_ok=True)
for f in sorted(os.listdir('/input')):
 if f.endswith('.in'):
  c=json.load(open('/input/'+f));n,m,h,g=c['name'],c['mood'],c['history'],c['message'];u=[x[6:]for x in h if x[:6]=='user: '];p=[x[11:]for x in h if x[:11]=='companion: '];d={w.lower()for w in W(g)if len(w)>2};r=[]
  for l in u:
   if any(len(w)>2 and w.lower()in d for w in W(l)):r+=[y for y in N(l)if y not in r]
  a=M[m];o='oh '+n+', '+a[0]
  if r:o+=' '+' '.join(r)
  if p and[w.lower()for w in W(o)]==[w.lower()for w in W(p[-1])]:o+=' '+a[1]
  s=[];e=''
  for y in N(g):
   if len(e)+len(y)>99:s+=[e];e=y
   else:e=e+' '+y if e else y
  if e:s+=[e]
  open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':o+'.','remember':s})+'\n')
