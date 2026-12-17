from lanes import *
import builtins,functools
print=functools.partial(builtins.print,file=sys.stderr)
out=sys.stdout.buffer
def unicode592(s):
 v=np.frombuffer(s,np.uint8)
 t=np.empty((len(v),2),np.uint8);t[:,0]=196+(v>>6);t[:,1]=128+(v&63)
 return t.tobytes()
class Memory(Lanes):
 def __init__(self,name,mods=(),sig=sig,needs='g',cap=11000000):
  self.name=name
  self.folder=name
  self.s=f"namespace Erdos592.{name}\n"
  self.fields={};self.params=needs;self.cap=cap
  if sig:self.add(sig)
 def val(self,k,x,w):
  if k in self.fields:
   assert np.array_equal(self.fields[k],x)
  else:
   self.fields[k]=x;self.s+=entry(k,self.folder,'Nat',field(x,w))
 def wide(self,k,x,widths):self.s+=entry(k,self.folder,'Nat',joinfields(x.T,widths))
 def route(self,k,idx,n):self.s+=entry(k,self.folder,'MapRows',routeOf(idx,n))
 def table(self,k,T,w):self.add(entry(k,self.folder,'Board',board(T,w)).rstrip())
 def finish(self,sym='proof'):
  self.s+=f'#print axioms {sym}\nend Erdos592.{self.name}\n'
  send(self.s);print(self.name,len(self.s),'chars; at',pos,'bytes',flush=True)

import os,re,subprocess,struct,hashlib,gc
pos=0
entries=[]
src592=[]
def send(t):
 src592.append(t)
def entry(name,folder,t,b):
 global pos
 i=len(entries)
 pos+=len(b)
 entries.append((folder,name,bytes(b)))
 return f'noncomputable def {name} : {t} := '+dict(Nat='const',Board='grid',Line='three',MapRows='route')[t]+f'592% {i} {len(b)}\n'
"""Check language refinements by a simultaneous induction on word length."""

def arcRequests(mode):
 mark=(mode=='bars')
 u=np.array([r[3:6]for r in moves()if r[2]==mark and r[0] in '<~r'],np.int32)
 return T('B'if mark else'A')[u,0]
def arcTable(S,k,kt,source,w,via,key,E,idx,heads,g='g',needs=None):
 assert key.shape[1]==3 and key.shape[0]==len(E)
 n=len(key);m=len(idx)
 for t,j in zip('XYZ',key.T):S.crop(k+t,kt,source,w,j,via,needs)
 a=' '.join(k+t for t in 'XYZ')
 support=source[key,0]
 S.add(f'noncomputable def {k}source := Board.names {a}')
 for i,js in enumerate(E.T):
  r=k+'z'+str(i);u=k+'move'+str(i)
  js=np.where(js<0,np.arange(n,dtype=np.int32),js)
  if np.array_equal(js,np.arange(n)):
   S.add(f'theorem {r} : Line.From {n} {w} {k}source (Board.branch {a} {i}) :=\n  ⟨⟨[],[],[]⟩,{k}source,⟨fun _ _ => rfl,fun _ _ => rfl,fun _ _ => rfl⟩,by decide +kernel⟩')
  else:
   S.route(u,js,n)
   S.add(entry(r+'L',S.folder,'Line',line(support[js],w)).rstrip())
   hs=[S.lane(r+t,n,n,w,u,k+t+'.id',r+'L.'+t.lower(),'keep') for t in 'XYZ']
   S.add(f'theorem {r} : Line.From {n} {w} {k}source (Board.branch {a} {i}) :=\n  ⟨{u},{r}L,⟨'+','.join(hs)+'⟩,by decide +kernel⟩')
 ok=' '.join(f'(ok{k}{t} {g})'for t in 'XYZ')
 S.thm(k+'rel',f'Line.Proved {n} {w} D {k}source',f'''by
  apply Board.arcs {g}.strict.blank {ok} (by decide +kernel)
  intro i hi
  rcases (by omega : i=0 ∨ i=1 ∨ i=2 ∨ i=3) with rfl|rfl|rfl|rfl
  · exact {k}z0
  · exact {k}z1
  · exact {k}z2
  · exact {k}z3''',needs)
 idx=np.maximum(idx,0)
 S.add(entry(k+'raw',S.folder,'Line',line(support[idx],w)).rstrip())
 S.add(entry(k+'aim',S.folder,'Line',line(heads,w)).rstrip())
 S.forward(k+'ref',n,idx,[w]*3,[k+t+'.id' for t in 'XYZ'],[k+'raw.'+c for c in 'xyz'],
   f'((line_all (n:={n}) (w:={w}) (T:={k}source) (D:=D)).mpr ({k}rel {g}))',f'tripleAt {w} D.Arc',needs)
 S.thm(k+'ready',f'Line.Proved {m} {w} D {k}raw',f'(line_all (n:={m}) (w:={w}) (T:={k}raw) (D:=D)).mp (get{k}ref {g})',needs)
 S.thm(k+'done',f'Line.Proved {m} {w} D {k}aim',f'Line.accepted {g}.strict.blank ({k}ready {g}) (by decide +kernel)',needs)
def arcs(name,mode):
 key,E,idx=data(mode,3)
 j='B'if mode=='bars'else'A'
 a,w,src,via=tables(j)
 S=Memory(name,['Atlas','Channels'],cap=13000000)
 arcTable(S,'z',src,T(j),w,via,key,E,idx,arcRequests(mode))
 S.finish('zdone')



def grant(S,P):
 n=len(P);S.table('P',P,24)
 S.add(f"""
structure Correct (D : Machine) extends Atlas.Correct D where
  project : P.Good {n} 24 D

theorem add (D : Machine) : P.Good {n} 24 (stack 23 D (P.automaton {n} 24)) :=
  Board.place (b:=23) D (by decide) (by decide +kernel) (by decide +kernel)

theorem exists_machine : ∃ D, Correct D := by
  obtain ⟨D,g⟩ := Atlas.exists_atlas
  exact ⟨stack 23 D (P.automaton {n} 24), g.reserve (b:=23) (by decide), add D⟩

variable {{D : Machine}} (g : Correct D)
""")
def aims(S,P):
 key,E,idx=data('targets',2,'imageData')
 n=len(E);m=len(idx)
 h=S.grab('U','A',key[:,0]);r=S.crop('V','P',P,24,key[:,1],'g.project')
 for i,f in enumerate('abcd'):
  u='s'+str(i);v='f'+str(i)
  S.route(v,E[:,i],n)
  r1=S.lane(u+'x',n,n,22,v,'U.id','U.'+f,'keep')
  r2=S.lane(u+'y',n,n,24,v,'V.id','V.'+f,'keep')
  S.add(f'theorem {u} : sync {n} 22 24 U V {i} := ⟨{v},{r1},{r2}⟩')
 S.thm('sub',f'All {n} 46 (link 22 (duo D false)) (cat {n} 22 U.id V.id)',
  f'synchronized (q:=false) {h} {r} (by decide +kernel) s0 s1 s2 s3')
 a,b=T('A')[key[idx,0],0],P[key[idx,1],0]
 S.val('plain',a,22);S.val('center',b,24)
 S.forward('Sub',n,idx,[22,24],['U.id','V.id'],['plain','center'],'(sub g)','link 22 D.Sub')
 print('targets',m,flush=True)
def erase(S,P):
 key,E,idx=data('image',3,'imageData')
 H=P[raw('image-aims',3,'imageData'),0]
 arcTable(S,'arc','P',P,24,'g.project',key,E,idx,H)
 print('arcs',len(key),len(idx),flush=True)
 M,E,refs=data('marked',4,'imageData')
 r,b,x,c=M.T
 n=len(M);m=len(refs)
 assert np.array_equal(H[:,:2],P[M[:,2:],0])
 S.val('quota',r,2)
 S.grab('Y','B',b)
 S.crop('Next','P',P,24,c,'g.project')
 for i,t in enumerate('abcd'):
  p='link'+t;f='step'+t
  S.route(f,E[:,i],n)
  A='arcaim.z' if i==3 else 'Next.'+t
  R='(dec2 '+str(n)+' quota)' if i==3 else 'quota'
  x0=S.lane(p+'x',n,n,24,f,'arcaim.x',A,'keep')
  y0=S.lane(p+'y',n,n,23,f,'Y.id','Y.'+t,'keep')
  w0=S.lane(p+'r',n,n,2,f,'quota',R,'keep')
  pred=f'Lift.edge {n} 24 23 arcaim Y Next quota {i}' if i<3 else f'Lift.skip {n} 24 23 arcaim Y quota'
  S.add(f'theorem {p} : {pred} := ⟨{f},{x0},{y0},{w0}⟩')
 S.thm('projected',f'All {n} 47 (link 24 D.Erases) (cat {n} 24 arcaim.x Y.id)',
  'Lift.valid (r:=quota) g.strict.blank (arcdone g) (okNext g) (okY g) (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) linka linkb linkc linkd')
 S.val('center',P[x[refs],0],24);S.val('marked',T('B')[b[refs],0],23)
 S.forward('Image',n,refs,[24,23],['arcaim.x','Y.id'],['center','marked'],'(projected g)','link 24 D.Erases')
 S.add(f'noncomputable def inputs := cat {m} 22 plain marked')
 S.thm('proof',f'All {m} 45 (link 22 D.Erases) inputs','Lift.transfer (n:=15164) (v:=24) (k:=23) (w:=22) (a:=plain) (b:=center) (c:=marked) (getSub g) (getImage g)')
 O=orders();Z=O[O[:,1]!=0]
 assert np.array_equal(T('A')[Z[:,7],0],S.fields['plain']) and np.array_equal(T('B')[Z[:,8],0],S.fields['marked'])
def joined(name):
 P=labelled(raw('P',5,'imageData'),23)
 S=Memory(name,['Atlas','Projection'],sig='',cap=13000000)
 grant(S,P);aims(S,P);erase(S,P)
 S.finish()


"""Use the same table and the same word to discharge three cut requests."""

def ignores(S):
 key,E,idx=data('unmarked',4,'scanData');n=len(key);m=len(idx)
 print('Ignore on',n,'rows',flush=True)
 terms=[]
 for k,u,p in zip(['bX','bA','bB','bC'],'BKKK',key.T):terms.append(S.grab(k,u,p))
 for i,t in enumerate('abcd'):
  f='fan'+t;S.route(f,E[:,i],n)
  hs=[]
  for k,w in zip(['bX','bA','bB','bC'],[23,21,21,21]):
   y=k+'.'+('id'if k!='bX' and i==3 else t)
   hs.append(S.lane(f+k,n,n,w,f,k+'.id',y,'keep'))
  S.add(f'theorem rule{t} : Navigator.fan {n} 23 21 bX bA bB bC {i} := ⟨{f},'+','.join(hs)+'⟩')
 S.thm('base',f'All {n} 86 (Navigator.any3 D 23 21) (Navigator.pack3 {n} 23 21 bX.id bA.id bB.id bC.id)',
  'Navigator.three '+" ".join(terms)+' (by decide +kernel) rulea ruleb rulec ruled')
 cols=['source','optionA','optionB','optionC']
 for z,u,p in zip(cols,'BKKK',key.T):
  S.val(z,T(u)[p[idx],0],bits(u))
 S.forward('Options',n,idx,[23,21,21,21],[k+'.id'for k in ['bX','bA','bB','bC']],cols,'(base g)','Navigator.any3 D 23 21')

def cutEdges(S,early,E):
 n=len(E);front='true'if early else'false'
 for i,t in enumerate('abcd'):
  f='via'+t;ms='enable'+t
  S.route(f,E[:,i],n)
  S.add(f'noncomputable def {ms} := Navigator.active {n} 23 {front} bar {i} X')
  heads=['flag','bar','prev','X.id','Y.id']
  vals=['flag',f'(Navigator.changeQ {n} {i} bar {ms})',f'(Navigator.changeM {n} {front} {i} prev {ms})',
   f'(mux {n} 23 {ms} X.id X.{t})',f'(Navigator.changeY {n} 21 {front} {i} {ms} Y)']
  ans=[]
  for j,(w,x,y) in enumerate(zip([1,2,2,23,21],heads,vals)):
   if j==2 and early:ans.append('find_zero _ _ _')
   else:ans.append(S.lane(f+'h'+str(j),n,n,w,f,x,y,'keep'))
  S.add(f'theorem edge{t} : Navigator.arc {n} 23 21 {front} flag bar prev X Y {i} := ⟨{f},'+','.join(ans)+'⟩')
 S.add(f'theorem step : ∀ k<4, Navigator.arc {n} 23 21 {front} flag bar prev X Y k := Navigator.all_arcs edgea edgeb edgec edged')
def capFlags(S,y):
 K=T('K');n=len(K);m=len(y)
 for i,t in enumerate('abc'):
  idx=body()[y,i]
  name='arrival'+t;f,u=S.path(name,n,idx)
  S.val(name,K[idx,5],1)
  p=S.lane(name+'x',n,m,21,f,'Basis.K.id','Y.'+t,'read',u)
  r=S.lane(name+'s',n,m,1,f,'Basis.K.accept',name,'read',u)
  S.thm('landing'+t,f'Navigator.Landing {m} 21 D Y.{t} {name}',f'Navigator.copied g.trim {u} {p} {r}')

def navigate(name,mode):
 early=mode=='before'
 module='Prefix'if early else 'Suffix'
 assert mode in ('before','after')
 front='true'if early else'false'
 S=Memory(name,['Atlas',module],cap=12500000)
 key,E,idx=data(mode,4 if early else 5,'scanData')
 n=len(E);m=len(idx)
 if early:
  f,j,x,y=key.T;prev=np.zeros_like(j)
 else:
  f,j,prev,x,y=key.T
  assert (prev[idx]==2).all()
  ignores(S)
 print('scan',mode,n,m,flush=True)
 S.val('flag',f,1);S.val('bar',j,2);S.val('prev',prev,2)
 S.grab('X','B',x);S.grab('Y','K',y)
 if early:capFlags(S,y)
 cutEdges(S,early,E)
 sources=['flag','bar','X.id','Y.id']
 dest=['ctl','index','left','right']
 ws=[1,2,23,21]
 bs=47
 typ='Navigator.run D 23 true'if early else'Navigator.suffixes D 23'
 intro='Navigator.before (x:=arrivala) (y:=arrivalb) (z:=arrivalc)' if early else 'Navigator.afterwards (t:=source) (a:=optionA) (b:=optionB) (c:=optionC)'
 support='(landinga g) (landingb g) (landingc g)' if early else '(getOptions g)'
 for k,v,w in zip(dest,[f,j,T('B')[x,0],T('K')[y,0]],ws):S.val(k,v[idx],w)
 if not early:
  ws=[2]+ws;bs+=2
  sources=['prev']+sources;dest=[f'(paint {m} (low {m}) 2 2)']+dest
 S.thm('aux',f'All {n} {bs} ({typ}) '+catExp(n,ws,sources),intro+' (m:=prev) g.strict.blank (okX g) (okY g) '+support+' (by decide +kernel) step')
 S.forward('Input',n,idx,ws,sources,dest,'(aux g)',typ)
 S.add(f'noncomputable def inputs := Navigator.tape {m} 23 ctl index left right')
 S.thm('proof',f'All {m} 47 (Navigator.run D 23 {front}) inputs','getInput g' if early else
  f'Navigator.suffix_start (v:=21) (w:=23) (b:=ctl) (j:=index) (x:=left) (y:=right) (getInput g)')
 S.finish()
def requested(mode):
 l=mode=='before'
 a,_,idx=data(mode,4 if l else 5,'scanData')
 b,j=a[:,:2].T;x,y=a[:,-2:].T
 return np.column_stack((b,j,T('B')[x,0],T('K')[y,0]))[idx]


def duo(name,mode,cap=11000000):
 key,E,idx=data(mode)
 l,r={'full':'AK','part':'BB','inside':'AA','outside':'AA'}[mode]
 a,b=bits(l),bits(r);n=len(E);m=len(idx)
 q='true' if mode=='outside' else 'false'
 print('Preparing',mode,l,r,n,m,flush=True)
 S=Memory(name,['Atlas','Synchronize'],cap=int(cap))
 h=S.grab('X',l,key[:,0]);g=S.grab('Y',r,key[:,1])
 print('Boards prepared',flush=True)
 for i,f in enumerate('abcd'):
  u='s'+str(i);v='f'+str(i)
  S.route(v,E[:,i],n)
  r1=S.lane(u+'x',n,n,a,v,'X.id','X.'+f,'keep')
  r2=S.lane(u+'y',n,n,b,v,'Y.id','Y.'+f,'keep')
  S.add(f'theorem {u} : sync {n} {a} {b} X Y {i} := ⟨{v},{r1},{r2}⟩')
 S.thm('auxiliary',f'All {n} {a+b} (link {a} (duo D {q})) (cat {n} {a} X.id Y.id)',
  f'synchronized (q:={q}) {h} {g} (by decide +kernel) s0 s1 s2 s3')
 a0,a1=requests(mode,l,r).T
 S.val('left',a0,a);S.val('right',a1,b)
 S.forward('Input',n,idx,[a,b],['X.id','Y.id'],['left','right'],'(auxiliary g)',f'link {a} (duo D {q})')
 S.add(f'noncomputable def inputs := cat {m} {a} left right')
 S.thm('proof',f'All {m} {a+b} (link {a} D.'+('Avoid' if mode=='outside'else 'Sub')+') inputs','getInput g')
 S.finish()


"""Produce finite duality matrices, one for each reversal instruction."""

def pairs():
 A=orders();j=A[A[:,1]==2][:,[6,7]]
 more=np.array([[z,w] for op,l,m,x,y,z,w in moves() if op in ['~','r']],np.int32)
 raw=np.vstack((j,more))
 uniq={};idx=[]
 for r in raw:idx.append(uniq.setdefault(tuple(r),len(uniq)))
 return np.array(list(uniq),np.int32),np.array(idx,np.int32)
def span(D,root):
 todo=[root];at={root:0};b=[]
 for j in todo:
  v=[]
  for a in D[j,:4]:
   if a not in at:at[a]=len(todo);todo.append(a)
   v.append(at[a])
  b.append(v)
 assert 0 in at and np.array_equal(D[todo,:4],np.array(todo)[b])
 return np.array(todo),np.array(b,np.int32)
def setting(D,x,y):
 xx,f=span(D,x);yy,g=span(D,y)
 a=powers(max(len(xx),len(yy)));n=1<<a
 def fill(t,f):
  w=np.pad(t,(0,n-len(t)))
  q=np.vstack((f,np.tile(f[0,3],(n-len(t),4)))).astype(np.int32)
  assert np.array_equal(w[q],D[w,:4])
  return w,q
 return a,*fill(xx,f),*fill(yy,g)
def affinity(D,x,f,y,g):
 n=len(x)
 m=np.empty((n,n),np.uint8);m[0]=D[x,4]
 used=np.zeros(n,bool);used[0]=True;todo=[0]
 for i in todo:
  for j,p in enumerate(g[i]):
   if not used[p]:used[p]=True;todo.append(p);m[p]=m[i,f[:,j]]
 m[~used]=0
 assert (D[y,4]==m[:,0]).all()
 for k in range(4):assert np.array_equal(m[:,f[:,k]],m[g[:,k]])
 return m
def matrix(S,name,m):
 b=np.packbits(m.ravel(),bitorder='little').tobytes().rstrip(b'\0')
 S.add(entry(name,S.folder,'Nat',u32(len(b))+b).rstrip())
def union(S,k,a,b,data,proof,pred,needs='g'):
 ws=pred[1];what=pred[0];tag=k+str(a)+'to'+str(b)
 if a+1==b:return proof(a)
 c=(a+b)//2
 u=union(S,k,a,c,data,proof,pred,needs);v=union(S,k,c,b,data,proof,pred,needs)
 S.wide(tag,data[a:b],ws)
 S.thm('done'+tag,f'All {b-a} {sum(ws)} ({what}) {tag}',f'All.join {u} {v} (by decide) (by decide +kernel) (by decide +kernel)',needs)
 return '(done'+tag+(' '+needs if needs else '')+')'
def matrix_check(S,q,x,y,f,g,m,off,total):
 n=len(m);a=powers(n)
 for t,h in zip(['L','R'],[x,y]):
  S.table(q+t,T('A')[h],22)
  S.thm(q+'board'+t,f'{q+t}.Good {n} 22 D',f'Board.section_of (j:={off}) (okHome g) (by decide) (by decide +kernel)')
  off+=n
 l=q+'L';r=q+'R'
 X=q+'M';Y=q+'N'
 matrix(S,X,m);matrix(S,Y,m.T)
 for i,k in enumerate('abc'):
  j=q+'e'+str(i)
  p=j+'p';t=j+'t';F=j+'F';G=j+'G'
  v=m[:,f[:,i]]
  S.route(F,f[:,i],n);S.route(G,g[:,i],n)
  matrix(S,p,v);matrix(S,t,v.T)
  if n<512:
   terms=['find_checked (by decide +kernel)']*4
  else:
   terms=[S.lane(j+b,n,n,w,route,src,dest,'keep') for b,w,route,src,dest in
    [('a',22,F,l+'.id',l+'.'+k),('b',22,G,r+'.id',r+'.'+k),('c',n,F,X,p),('d',n,G,Y,t)]]
  S.add(f'theorem {j} : Mirror.edge {a} 22 {l} {r} {X} {Y} {i} := ⟨{F},{G},{p},{t},'+','.join(terms)+',by decide +kernel⟩')
 u,v=T('A')[[x[0],y[0]],0]
 S.thm(q+'rev',f'D.Rev (row {n} 22 {l}.id 0) (row {n} 22 {r}.id 0)',
  f'Mirror.reverse_ok (a:={a}) (x:={X}) (y:={Y}) g.strict.blank ({q}boardL g) ({q}boardR g) (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel) {q}e0 {q}e1 {q}e2')
 S.thm(q+'atom',f'All 1 44 (link 22 D.Rev) (cat 1 22 {u} {v})',
  f'Mirror.answer (k:={a}) (T:={l}) (U:={r}) ({q}rev g) (by decide +kernel) (by decide +kernel)')
def reversals(name,first,end):
 src,idx=pairs();rows=src[int(first):int(end)]
 S=Memory(name,['Atlas','Singleton'],cap=10000000)
 D=machine('normal')
 jobs=[setting(D,*p)for p in rows]
 take=np.concatenate([t for (a,x,f,y,g)in jobs for t in (x,y)])
 S.grab('Home','A',take)
 off=0
 for i,(a,x,f,y,g)in enumerate(jobs):
  m=affinity(D,x,f,y,g)
  matrix_check(S,'r'+str(i),x,y,f,g,m,off,len(take))
  off+=len(x)+len(y)
 assert off==len(take)
 values=T('A')[rows,0]
 b=union(S,'block',0,len(rows),values,lambda i:f'(r{i}atom g)',('link 22 D.Rev',[22,22]))
 S.wide('inputs',values,[22,22])
 S.thm('proof',f'All {len(rows)} 44 (link 22 D.Rev) inputs',b)
 S.finish()



import json
root310=base.parent/'blocks310'
jobs=json.loads((root310/'jobs.json').read_text())
group310=jobs['groups']
who={int(l):int(e[0])for l,e in jobs['rows'].items()}
menu=portData()
def unpack(p):
 i=0
 out=[]
 while i<len(p):
  h=int.from_bytes(p[i:i+4],'little')
  out.append(p[i+4:i+4+h]);i+=4+h
 assert i==len(p) and len(out)==11
 n,w,k,r=[int.from_bytes(out[t],'little')for t in [0,1,8,10]]
 def col(q,x,b):
  z=np.unpackbits(np.frombuffer(q,np.uint8),bitorder='little',count=x*b) if len(q)*8>=x*b else np.pad(np.unpackbits(np.frombuffer(q,np.uint8),bitorder='little'),(0,x*b-8*len(q)))
  return ((1<<np.arange(b,dtype=np.uint32))@z.reshape(b,x)).astype(np.int32)
 return n,w,k,r,col(out[9],k,w),np.column_stack([col(t,n,w)for t in out[2:7]]+[col(out[7],n,1)])

def chunks(rows,cap):
 a=[];k=0
 for v in rows:
  n=len(menu[v][3])
  if a and k+n>cap:yield a;a=[];k=0
  a.append(v);k+=n
 if a:yield a
def tr_rows(c):
 return [l for l in menu if who[l]==l and menu[l][0]==c]
def exchange(S,name,key):
 g,r,leaf,V=menu[key];ref='Ex'+str(key)
 N,w,k,j,z,U=unpack((root310/('b'+str(key)+'.port')).read_bytes())
 assert N==len(V) and k==len(leaf) and k<=N
 assert np.array_equal(V[z],leaf)and V[j]==r
 assert np.array_equal(U[:,0],np.arange(N))
 c='B'if g else'A';width=bits(c)
 dest=T(c);src=dest[V,0]
 assert np.array_equal(dest[V,1:5],src[U[:,1:5]]) and np.array_equal(U[:,5],dest[V,5])
 x='go'+str(key);q='flow'+str(key);block=name
 S.val(x,dest[leaf,0],width)
 for i,a in enumerate([*U[:,1:5].T,z]):
  f=q+str(i)
  if not a.any()and len(a)==N:
   S.route(f,np.zeros_like(a),N)
  else:S.route(f,a,N)
 expr='⟨'+','.join(q+str(i)for i in range(5))+'⟩';addr=dest[r,0]
 S.add(f"noncomputable def sc{key} : Port.Scheme := {expr}")
 S.thm('use'+str(key),f'Covers D {k} {width} {x} {addr}',
  f'Port.transport (s:=sc{key}) (v:={width}) (r:={addr}) (x:={x}) (T:={block}) {ref}.proof (ok{block} g) (by decide +kernel)')
def collation(S,c,rows,top=True):
 t='AB'[c];w=bits(t);C=T(t)
 whole='page'+t;U=np.concatenate([menu[l][3] for l in rows])
 if top:S.grab(whole,t,U)
 else:
  S.table(whole,C[U],w)
  S.add(f'variable (gp : {whole}.Good {len(U)} {w} D)')
  S.thm('ok'+whole,f'{whole}.Good {len(U)} {w} D','gp',needs='gp')
 def subsets(name,ls,start,cap):
  j=start
  V=C[U[j:j+sum(len(menu[h][3])for h in ls)]]
  for batch in chunks(ls,cap):
   off=j-start
   m=sum(len(menu[h][3]) for h in batch)
   tag='block'+str(batch[0])if len(batch)==1 else 'sector'+str(batch[0])+'u'+str(cap)
   S.table(tag,V[off:off+m],w)
   S.thm('ok'+tag,f'{tag}.Good {m} {w} D',f'Board.window (j:={off}) (U:={tag}) (m:={m}) (ok{name} g) (by decide)'+' (by decide +kernel)'*6)
   if len(batch)==1:exchange(S,tag,batch[0])
   else:subsets(tag,batch,j,cap//12)
   j+=m
  assert j-start==len(V)
 subsets(whole,rows,0,235000)
def xmodule(name,c,rows=None,top=True):
 if rows is None:rows=tr_rows(c)
 S=Memory(name,['Atlas','Wide','Recode']+['DFA%03d'%n for n,group in enumerate(group310)if set(group)&set(rows)],cap=10500000)
 collation(S,c,rows,top)
 S.finish('use'+str(rows[-1]))


def inputs(s):
 v=tapes(s).copy()
 v[:,1:]=T('K')[v[:,1:],0]
 return v
def score(S,tag,s,which):
 M=inputs(s);n=len(which);k=tag+'len';x,y,z=[tag+v for v in 'XYZ']
 sc=dict(F='true true',L='true false',R='false true')[s]
 for name,col,w in zip([k,x,y,z],M[which].T,[5,21,21,21]):S.val(name,col,w)
 expr=f'(node {n} 21 {k} {x} {y} {z})'
 h=S.get(tag+'Read',which,M,[5,21,21,21],f'Tuned.data{s}',f'(Tuned.proof{s} g.strict.blank g.seeds g.trim)',f'scored 21 D {sc}',expr)
 return [k,x,y,z],h
wholePred='fun v => D.Names v (Wins 35)'
def full(name):
 S=Memory(name,['Atlas','Tuned','Incline','Hand'])
 O=orders();Q=O[O[:,3]==0]
 N=len(Q)
 cols,score0=score(S,'fg','F',Q[:,4])
 a=requests('full','A','K')
 assert np.array_equal(a[:,1].reshape(-1,3),np.array([S.fields[k]for k in cols[1:]]).T)
 v=T('A')[Q[:,6],0]
 assert np.array_equal(np.repeat(v,3),a[:,0])
 S.val('covered',v,22)
 args=[]
 for i,c in enumerate(cols[1:]):
  args.append(S.get('cx'+str(i),np.arange(i,3*N,3),a,[22,21],'Incline.inputs','(Incline.proof g)','link 22 D.Sub',f'(cat {N} 22 covered {c})'))
 [k,x,y,z]=cols
 S.thm('proof',f'All {N} 22 ({wholePred}) covered',f'Hand.whole (n:={N}) (k:={k}) (x:={x}) (y:={y}) (z:={z}) (a:=covered) {score0} '+" ".join(args))
 S.finish()

from reversals import pairs

def shapes():
 O=orders()
 U=O[O[:,1]!=0]
 R,_=pairs()
 B=T('B')
 A=T('A')
 def cuts(early):
  a,_,idx=data('before' if early else 'after',4 if early else 5,'scanData')
  b,j=a[idx,:2].T;x,y=a[idx,-2:].T
  return np.column_stack((b,j,B[x,0],T('K')[y,0]))
 return dict(prefixes=(cuts(True),[1,2,23,21],'Navigator.run D 23 true'),
     suffixes=(cuts(False),[1,2,23,21],'Navigator.run D 23 false'),
     insertions=(np.column_stack((A[U[:,7],0],B[U[:,8],0])),[22,23],'link 22 D.Erases'),
     mirrors=(A[R[:337],0],[22,22],'link 22 D.Rev'),
     lastMirror=(A[R[337:],0],[22,22],'link 22 D.Rev'),
     inside=(requests("inside","A","A"),[22,22],'link 22 D.Sub'),
     outside=(requests("outside","A","A"),[22,22],'link 22 D.Avoid'))

def supply(name="Supply"):
 S=Memory(name,['Atlas','Navigator'],sig='')
 clauses=[]
 for k,(u,ws,what)in shapes().items():
  S.wide('v'+k,u,ws)
  clauses.append(f'  {k} : All {len(u)} {sum(ws)} ({what}) v{k}')
 S.add('structure Correct (D : Machine) extends Atlas.Correct D where\n'+'\n'.join(clauses))
 S.finish('Correct')

def agencies(name="Agency"):
 S=Memory(name,['Supply','Tuned','Hand','Partitions'],sig='variable {D : Machine} (g : Supply.Correct D)')
 O=orders();d=shapes()
 B=T('B');A=T('A')
 R,reverseRefs=pairs()
 P=O[O[:,1]!=0]
 H=np.column_stack((B[P[:,8],0],B[P[:,9],0]))
 assert np.array_equal(H,requests('part','B','B'))
 def collect(key,ref,mask,expr):
  u,ws,what=d[key]
  return S.get(ref,mask,u,ws,'Supply.v'+key,'g.'+key,what,expr)
 for lab,(cid,side,span,root,order,flags_) in getLibrary().items():
  r=B[root,0];tag='tag'+str(cid)
  S.add(f"def {tag} : Labels := Hand.labels "+" ".join(str(bool(t)).lower()for t in flags_)+" "+" ".join(map(str,order)))
  S.add(f"theorem small{cid} : ∀ i, {tag}.index i < 4 := by intro i;cases i <;> decide")
  for op in range(3):
   filt=(O[:,2]==cid)&(O[:,1]==op)
   Q=O[filt];n=len(Q)
   if n==0:continue
   key='b'+str(cid)+('u','p','q')[op]
   direction=Q[0,3]
   s='FLR'[direction]
   assert s in 'LR' and (s==side)==(op!=0)
   l='true' if s=='L' else 'false';kmax=35-span if op else span
   xname=key+'M'
   S.val(xname,B[Q[:,8 if op else 6],0],23)
   cols,p=score(S,key,s,Q[:,4])
   [k,x,y,z]=cols
   args=[]
   for i,(c,j,b) in enumerate(zip(cols[1:],order,flags_)):
    idx=3*np.where(filt[O[:,3]==direction])[0]+i
    key2='prefixes'if s=='L' else 'suffixes'
    val=d[key2][0][idx]
    assert np.array_equal(val,np.column_stack((np.full(n,b),np.full(n,j),S.fields[xname],S.fields[c])))
    S.add(f"noncomputable def {key}t{i} := Navigator.tape {n} 23 (bCol {n} {str(bool(b)).lower()}) (numCol {n} 2 {j}) {xname} {c}")
    args.append(collect(key2,key+'Scan'+str(i),idx,key+'t'+str(i)))
   pred=f"fun v => D.Names v (Hand.side {l} {kmax} {tag})"
   S.thm(key+'half',f'All {n} 23 ({pred}) {xname}',f'Hand.half (n:={n}) (k:={k}) (x:={x}) (y:={y}) (z:={z}) (a:={xname}) (tag:={tag}) (l:={l}) (m:={kmax}) {p} '+" ".join(args)+f' small{cid} (by decide +kernel)')
   if not op:continue
   idx=np.where(filt[O[:,1]!=0])[0]
   ename=key+'E'
   S.val(ename,A[Q[:,7],0],22)
   er=collect('insertions',key+'Erase',idx,f'(cat {n} 22 {ename} {xname})')
   sb=S.get(key+'Subset',idx,H,[23,23],'Partitions.inputs','(Partitions.proof g.toCorrect)','link 23 D.Sub',f'(cat {n} 23 {xname} (numCol {n} 23 {r}))')
   lib=f'(q : D.Names {r} (Hand.side {"false" if s=="L" else "true"} {span} {tag}))'
   S.thm(key+'solve '+lib,f'All {n} 22 ({wholePred}) {ename}',f'Hand.complete (n:={n}) (u:={span}) (m:={kmax}) (r:={r}) (a:={xname}) (x:={ename}) (tag:={tag}) (l:={l}) q ({key}half g) {er} {sb} (by decide) (by decide)')
   if op==2:
    v=key+'W';S.val(v,A[Q[:,6],0],22)
    js=reverseRefs[:(O[:,1]==2).sum()][filt[O[:,1]==2]]
    rev=collect('mirrors',key+'Flip',js,f'(cat {n} 22 {v} {ename})')
    S.thm(key+'rev '+lib,f'All {n} 22 ({wholePred}) {v}',f'Hand.reverse (n:={n}) (x:={v}) (y:={ename}) ({key}solve g q) {rev}')
   else:assert np.array_equal(Q[:,6],Q[:,7])
 S.finish("b24qrev")


from reversals import pairs
import json
files310=json.loads((base.parent/'blocks310'/'jobs.json').read_text())
uid={int(l):int(e[0])for l,e in files310['rows'].items()}
pools=portData()
def give(k):
 m,r,x,morph=pools[k]
 C=T('AB'[m]);w=22+m
 return w,C[r,0],C[x,0]
allUids=[l for l in pools if l==uid[l]]
which={l:i//32 for i,l in enumerate(allUids)}
def vouchers(name='Vouchers',concrete=False):
 S=Memory(name,['Atlas']+(['Ordinary','Annotated']if concrete else []),sig='')
 fields=[[]for _ in range(max(which.values())+1)]
 sources=[[]for _ in range(len(fields))]
 for k in allUids:
  w,r,v=give(k)
  S.val('x'+str(k),v,w)
  fields[which[k]].append(f'  u{k} : Covers D {len(v)} {w} x{k} {r}')
  src='Annotated' if w==23 else 'Ordinary'
  sources[which[k]].append(f'{src}.use{k} g')
 tabs=[]
 for j,t in enumerate(fields):
  S.add(f'structure Group{j} (D : Machine) : Prop where\n'+'\n'.join(t))
  tabs.append(f'  a{j} : Group{j} D')
  if concrete:
   S.add(f'theorem take{j} {{D : Machine}} (g : Atlas.Correct D) : Group{j} D := ⟨'+', '.join(sources[j])+'⟩')
 S.add('structure Ready (D : Machine) : Prop where\n'+'\n'.join(tabs))
 if concrete:
  S.add('theorem provide {D : Machine} (g : Atlas.Correct D) : Ready D := ⟨'+', '.join(f'take{j} g'for j in range(len(tabs)))+'⟩')
 S.finish('provide' if concrete else 'Ready')

def programs():
 O=orders();L=getLibrary();lab={}
 W={}
 k=0
 family={}
 pos={}
 for l,(p,x,u,s) in pools.items():
  R=O[k:k+len(u)]
  assert len(R)==len(u) and (R[:,6]==u).all()
  for j,(m,u0)in enumerate(R[:,1:3]):
   family.setdefault((int(m),int(u0)),[]).append(k+j)
   pos[k+j]=len(family[int(m),int(u0)])-1
  k+=len(u)
 start=0
 records={}
 for l,(p,x,u,s) in pools.items():
  R=O[start:start+len(u)];selection=set(map(tuple,R[:,1:3]))
  if len(selection)==1:
   c=tuple(map(int,R[0,1:3]))
   i=pos[start]
   assert family[c][i:i+len(u)]==list(range(start,start+len(u)))
   records[l]=c,i
  else:
   assert l==41696
   keys=sorted(map(lambda v:tuple(map(int,v)),selection))
   ids=[j for c in keys for j in family[c]]
   assert sorted(ids)==list(range(start,start+len(u)))
   records[l]=(8,0),0
   family[(8,0)]=sorted(ids)
   mix=keys,np.argsort(ids)
  start+=len(u)
 groups=[];current=[];plain=[];using=None
 arcCount=[0,0];revN=inside=0
 for op,l,m,x,y,z,t in moves():
  if op=='S':assert x==2 and not m;continue
  if op=='u':current=[];using=x;continue
  if op=='U':
   assert using==x and len(current)>0
   first=current[0]
   while first[0]!='G':first=first[-1][0]
   cid=records[first[1]][0][1]
   groups.append((cid,x,current))
   current=[];using=None;continue
  st=current if m else plain
  num=-1;idx=-1;within=-1;children=[]
  if op in '<~':
   while st and st[-1][1]>l:children.append(st.pop())
   assert children
   children=children[::-1]
  if op in '<~r':
   num=arcCount[m];arcCount[m]+=1
  if op in '~r':
   idx=323+revN;revN+=1
   assert (pairs()[0][idx]==[z,t]).all()
  if op=='r':within=inside;inside+=1
  st.append((op,l,m,x,y,z,t,num,idx,within,children))
 assert set(c for c,x,u in groups)==set(range(26)) and inside==8
 assert arcCount==[1616,281] and revN==15
 return groups,plain,records,family,mix


def language(cid):
 if cid is None:return '(Wins 35)'
 c,side,n,x,o,f=list(getLibrary().values())[cid]
 assert c==cid
 return f'(Hand.side {"false" if side=="L" else "true"} {n} Agency.tag{cid})'
def target(q):
 a,c=q
 if c==-1:return 'Complete.covered','(Complete.proof g.toCorrect)','g'
 if a==0:return f'Agency.b{c}uM',f'(Agency.b{c}uhalf g)','g'
 if a==1:return f'Agency.b{c}pE',f'(Agency.b{c}psolve g (claim{c} g v))','g v'
 if a==2:return f'Agency.b{c}qW',f'(Agency.b{c}qrev g (claim{c} g v))','g v'
 raise ValueError

class Finish:
 def __init__(self,S):
  groups,plain,records,family,mix=programs()
  self.S=S;self.family=family;self.records=records;self.mix=mix
  self.T0=T('A');self.T1=T('B')
  self.O=orders()
  self.support={}
  self.L=list(getLibrary().values())
  for cid,x,tree in groups:
   self.zone((0,cid),cid)
   h=self.actions(tree,x,cid)
   assert self.L[cid][3]==x
   S.thm(f'claim{cid}',f'D.Names {self.T1[x,0]} {language(cid)}',h)
  for q in family:
   if q[0]==0 and q[1]>=0:continue
   self.zone(q,None)
  h=self.actions(plain,2,None)
  S.thm('solved',f'D.Names {self.T0[2,0]} (Wins 35)',h)
 def weave(self):
  S=self.S
  Q,idx=self.mix
  V=np.empty((0,1),np.int32)
  h=None
  pred='fun p => D.Names p (Wins 35)'
  for i,q in enumerate(Q):
   u=self.T0[self.O[self.family[q],6],:1]
   name,h2,_=target(q)
   V=np.vstack((V,u))
   if not i:h=h2;continue
   t='mix'+str(i)
   S.val(t,V[:,0],22)
   S.thm(t+'ok',f'All {len(V)} 22 ({pred}) {t}',f'All.join {h} {h2} (by decide) (by decide +kernel) (by decide +kernel)')
   h=f'({t}ok g v)'
  assert np.array_equal(V[idx,0],self.T0[self.O[self.family[(8,0)],6],0])
  S.val('mixed',V[idx,0],22)
  h=S.get('Woven',idx,V,[22],t,h,pred,'mixed')
  return 'mixed',h,'g v'
 def zone(self,q,cid):
  L=language(cid)
  w=22 if cid is None else 23
  S=self.S
  v=self.O[self.family[q],6]
  grid=self.T0 if cid is None else self.T1
  arr=grid[v,0]
  name,proof,needs=target(q) if q!=(8,0)else self.weave()
  lines=sorted((j,l)for l,(group,j)in self.records.items()if group==q)
  def split(a,b,ks,col,h):
   if len(ks)<12 or b-a<500:
    for j,l in ks:
     assert a<=j<b
     self.support[l]=j-a,h
    return
   u=len(ks)//2;t=ks[u][0]
   for start,end,run in [(a,t,ks[:u]),(t,b,ks[u:])]:
    k='stripe'+str(run[0][1])+'v'+str(end-start)
    S.val(k,arr[start:end],w)
    S.thm('part'+k,f'All {end-start} {w} (fun p => D.Names p {L}) {k}',f'All.slice (j:={start-a}) (m:={end-start}) (y:={k}) {h} (by decide) (by decide +kernel)',needs)
    split(start,end,run,k,'(part'+k+' '+needs+')')
  split(0,len(arr),lines,name,proof)

 def pair(self,id_,i,x,y):
  return f'(packed_pair (i:={i}) (x:={x}) (y:={y}) (w:=22) g.{id_} (by decide) (by decide) (by decide +kernel))'
 def actions(self,tree,init,cid):
  S=self.S;L=language(cid)
  W=self.T0[:,0] if cid is None else self.T1[:,0]
  cur=init;r=W[cur]
  h=f'(Machine.pending D {r} {L})'
  uses=False
  for pos,(op,l,m,x,y,z,t,num,idx,within,kids) in enumerate(tree):
   assert cur==x and m==(cid is not None)
   if op=='G':
    assert pos==len(tree)-1 and pools[l][1]==x
    kk=uid[l]
    j,source=self.support[l]
    w,base,values=give(kk)
    assert W[x]==base
    cp=f'(Covers.fromPart (L:={L}) (j:={j}) v.a{which[kk]}.u{kk} {source} (by decide) (by decide +kernel))'
    return cp if not pos else f'(closes {h} {cp})'
   domain=('Lattice' if m else 'Domains')
   split=f'(Line.result (i:={num}) (a:={W[x]}) (b:={W[y]}) (c:={W[z]}) ({domain}.zdone g.toCorrect) (by decide) (by decide +kernel) (by decide +kernel) (by decide +kernel))'
   if op in '~r':
    rev=self.pair('mirrors'if idx<337 else'lastMirror',idx if idx<337 else 0,W[z],W[t])
   if op in '<~':
    sub=self.actions(kids,t,cid)
    if op=='~':sub=f'(Machine.Rev.wins {rev} {sub})'
    else:assert t==z
    u=f'Machine.Pending.advance {h} {split} {sub}'
    uses=True
   else:
    assert op=='r' and within in range(8) and cid is None
    u=f'Machine.Pending.mirror {h} {split} {rev} '+self.pair('inside',within,W[t],r)+' '+self.pair('outside',within,W[t],W[x])
   tname='step'+str(l)
   needs='g v'if uses else'g'
   S.thm(tname,f'D.Pending {L} {r} {W[y]}',u,needs)
   h='('+tname+' '+needs+')'
   cur=y
  assert cur==0
  return f'(Machine.Pending.finish {h} g.strict.blank)'

def finish(name='Conclusion'):
 S=Memory(name,['Complete','Vouchers','Agency','Apply','Domains','Lattice'],sig='variable {D : Machine} (g : Supply.Correct D) (v : Vouchers.Ready D)',needs='g v')
 Finish(S)
 S.table('toggle',T('A')[2:4],22)
 S.thm('toggle_ok','toggle.Good 2 22 D','Board.window (j:=2) (U:=toggle) (m:=2) g.plain (by decide)'+' (by decide +kernel)'*6,needs='g')
 S.thm('clocks','OddClock 3 35','odd_language (x:=2097154) (y:=2097155) (toggle_ok g) (by decide +kernel) (solved g v)')
 S.add('open Ordinal\nuniverse u\ninclude g v in\ntheorem result : OrdinalCardinalRamsey ((ω : Ordinal.{u}) ^ (ω ^ (3 : ℕ) : Ordinal.{u})) ((ω : Ordinal.{u}) ^ (ω ^ (3 : ℕ) : Ordinal.{u})) 3 :=\n  Clock.at_three (clocks g v)')
 S.finish('result')
send(Path('Header.lean.in').read_text(encoding='utf8'))
reversals('LastMask',337,338)
xmodule('Ordinary',0)
navigate('Prefixes','before')
navigate('Suffixes','after')
joined('Insertion')
xmodule('Annotated',1)
reversals('Symmetric',0,337)
duo('Contained','inside')
duo('Disjoint','outside')
supply()
agencies()
full('Complete')
vouchers(concrete=True)
finish()
send(Path('Positive.lean.in').read_text(encoding='utf8'))
send(Path('Triangles.lean.in').read_text(encoding='utf8'))
import triangles
triangles.emit(send,entry)
send(Path('Classification.lean.in').read_text(encoding='utf8'))
def run_proof():
 src=''.join(src592)
 order=[int(v)for v in re.findall('592% ([0-9]+) [0-9]+',src)]
 assert sorted(order)==list(range(len(entries)))
 assert src.count("PIPENUM592")==1
 total=sum(len(x[2])for x in entries)
 print('proof source',len(src.encode()),'bytes +',len(entries),'tables',total,'bytes',flush=True)
 for sym in ('menu','pools','group310','who','files310','uid','allUids','which','jobs'):
  globals().pop(sym,None)
 T.cache_clear()
 gc.collect()
 dr,dw=os.pipe()
 assert hashlib.sha256(src.replace('PIPENUM592','3').encode()).hexdigest()=='c3e336a7bb165629af50ad7313370f99d06f95aafe7e2b8ccca4b3dd0e8f1965'
 lp=src.replace('PIPENUM592',str(dr)).encode()
 print('source',hashlib.sha256(lp).hexdigest(),flush=True)
 rd,wd=os.pipe()
 header=re.match(b'(?:import [^\n]*\n)+',lp)
 if not header:raise ValueError('missing imports')
 driver=b'import Lean.Elab.Frontend\n'+header.group(0)+(Path('Frontend.lean.in').read_text(encoding='utf8')).replace('BODYNUM592',str(rd)).encode()
 body=lp[header.end():]
 p=subprocess.Popen(['lean','-j1','-DwarningAsError=true','--stdin'],stdin=subprocess.PIPE,pass_fds=(dr,rd))
 os.close(rd)
 os.close(dr)
 import threading,time
 def inspect_ram():
  while p.poll() is None:
   try:
    lines=open('/proc/'+str(p.pid)+'/status').readlines()
    py=[s.strip() for s in open('/proc/self/status') if s.startswith('RssAnon:')]
    sysram=[s.strip() for s in open('/proc/meminfo') if s.startswith('MemAvailable:')]
    print('Lean',*(v.strip()for v in lines if v.startswith(('RssAnon:','VmRSS:','VmHWM:'))),*py,*sysram,flush=True)
   except (OSError,IndexError):
    return
   time.sleep(90)
 threading.Thread(target=inspect_ram,daemon=True).start()
 last=None
 digest=hashlib.sha256()
 failed=False
 try:
  with os.fdopen(dw,'wb',buffering=0)as records:
   with p.stdin as sin:
    sin.write(driver)
   with os.fdopen(wd,"wb")as decls:
    decls.write(body)
   for j,i in enumerate(order):
    folder,name,b=entries[i];entries[i]=None
    if last!=folder or (j+1)%2000==0:
     print('sending',j+1,folder,name,flush=True)
     last=folder
    data=struct.pack('<II',i,len(b))
    padding=bytes((-8-len(b))%4096)
    digest.update(data);digest.update(b)
    packet=memoryview(data+b+padding)
    for k in range(0,len(packet),4096):
     wrote=records.write(packet[k:k+4096])
     if wrote!=4096:raise RuntimeError('short record')
   print('certificates',digest.hexdigest(),flush=True)
   src592.clear()
   gc.collect()
 except BrokenPipeError:
  failed=True
 status=p.wait()
 print('Lean exit',status,flush=True)
 sys.exit(status if status else int(failed))

def dump_seatF():
 src=''.join(src592)
 order=[int(x)for x in re.findall('592% ([0-9]+) [0-9]+',src)]
 assert sorted(order)==list(range(len(entries)))
 s3=src.replace('PIPENUM592','3')
 h=hashlib.sha256(s3.encode()).hexdigest()
 print('SEATF assembled source sha256',h,'MATCH' if h=='c3e336a7bb165629af50ad7313370f99d06f95aafe7e2b8ccca4b3dd0e8f1965' else 'MISMATCH',flush=True)
 open('/home/exedev/MathDyad/subs-1217/F/logs/assembled_body.lean','w',encoding='utf8').write(s3)
 d=hashlib.sha256()
 for i in order:
  folder,name,b=entries[i]
  d.update(struct.pack('<II',i,len(b)));d.update(b)
 c=d.hexdigest()
 print('SEATF certificates',c,'MATCH' if c=='3019a0daa9a23dd9ee3a77c49e7890b595699c3948c21fd5e5a10c80a4834b4a' else 'MISMATCH',len(entries),'tables',sum(len(x[2]) for x in entries),'bytes',flush=True)
dump_seatF()
