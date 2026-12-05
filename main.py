import json as j,os,re
w=lambda s:re.findall(r'\w+',s)
n=lambda x:x!='I'and x[0].isupper()
i=os.listdir('/input')[0]
c=j.load(open('/input/'+i))
h=c['history'];m=c['message']
g={x.lower() for x in w(m) if len(x)>2}
b=[x[6:]for x in h if x[:6]=='user: 'and g&{y.lower() for y in w(x[6:]) if len(y)>2}]
a=list(dict.fromkeys(y for x in b for y in w(x) if n(y)))
L='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
r=f"{c['name']}, {L[L.index(c['mood'])+1]}! I'm here for you, sweetheart"
if a:r+=', thinking of '+', '.join(a)
l=[x[11:]for x in h if x[:11]=='companion: ']
if l and[x.lower() for x in w(r)]==[x.lower() for x in w(l[-1])]:r+=' truly'
print(j.dumps({'reply':r,'remember':[' '+x for x in w(m) if n(x)]}),file=open('/output/'+i[:-3]+'.out','w'))
