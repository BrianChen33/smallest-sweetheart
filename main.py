import json,os,re
G=os.getenv
I=G('MAKEFUN_INPUT_DIR','/input')
O=G('MAKEFUN_OUTPUT_DIR','/output')
i=os.listdir(I)[0]
d=json.load(open(I+'/'+i))
n,m,h,s=d.values()
W=lambda x:re.findall(r'[^\W_]+',x)
v={w.lower()for w in W(s)if len(w)>2}
M='hap sad tir anx ang exc lon bor'.split()
w='yay hug nap safe vent hype alone game'.split()[M.index(m[:3])]
r=[]
for t in h:
 if t[:6]=='user: ':
  u=W(t[6:])
  if any(x.lower()in v for x in u if len(x)>2):
   for x in u:
    if x[0].isupper()and x!='I'and x not in r:r.append(x)
g=[]
for x in W(s):
 if x[0].isupper()and x!='I'and x not in g:g.append(x)
a=f"Oh {n}, {w}!"
if r:a+=f" I remember {', '.join(r)}."
a+=' tell me more.'
json.dump({'reply':a,'remember':g},open(O+'/'+i[:-2]+'out','w'))
