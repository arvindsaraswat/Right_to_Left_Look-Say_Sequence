"""Exact right-to-left look-and-say certificate verifier. Python 3 standard library only. Run python verify.py."""
import json, math
from pathlib import Path
from itertools import groupby
from collections import Counter, deque
from decimal import Decimal, getcontext
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
A=D['atoms']; rules=D['rules']; initial=D['initial']; n=len(A)
def U(s):return ''.join(str(sum(1 for _ in g))+d for d,g in groupby(s[::-1]))
s='1'
for _ in range(25):s=U(s)
assert ''.join(A[i] for i in initial)==s
assert len(set(A))==n
for i,a in enumerate(A):assert U(a)==''.join(A[j] for j in rules[i])
pairs=set(zip(initial,initial[1:]))
for r in rules:pairs.update(zip(r,r[1:]))
q=list(pairs)
while q:
 a,b=q.pop();p=(rules[b][-1],rules[a][0])
 if p not in pairs:pairs.add(p);q.append(p)
assert all(A[a][-1]!=A[b][0] for a,b in pairs)
print('Exact substitution:',n,'blocks;',len(pairs),'boundary pairs; all valid.')
# Reachability, then strongly connected components (Kosaraju).
adj=[set(r) for r in rules];rev=[set() for _ in A]
for i,row in enumerate(adj):
 for j in row:rev[j].add(i)
seen=set();order=[]
def dfs(u):
 seen.add(u)
 for v in adj[u]:
  if v not in seen:dfs(v)
 order.append(u)
for i in range(n):
 if i not in seen:dfs(i)
seen=set();comps=[]
def back(u,c):
 seen.add(u);c.append(u)
 for v in rev[u]:
  if v not in seen:back(v,c)
for u in reversed(order):
 if u not in seen:
  c=[];back(u,c);comps.append(c)
comps.sort(key=len,reverse=True)
assert [len(c) for c in comps]==[132,8]+[1]*18
C=comps[0];loc={v:i for i,v in enumerate(C)};m=len(C)
# Matrix convention: B[i,j] = multiplicity of block i in image of j.
rows=[[] for _ in C]
for j,u in enumerate(C):
 for v,w in Counter(rules[u]).items():
  if v in loc:rows[loc[v]].append((j,w))
dist={C[0]:0};q=[C[0]]
for u in q:
 for v in adj[u]:
  if v in loc and v not in dist:dist[v]=dist[u]+1;q.append(v)
g=0
for u in C:
 for v in adj[u]:
  if v in loc:g=math.gcd(g,dist[u]+1-dist[v])
assert len(dist)==m and g==1
print('Dominant component: 132 blocks, strongly connected, period 1 (primitive).')
# Every other component has spectral radius <= 1, by internal column sums.
for c in comps[1:]:
 cs=set(c)
 assert all(sum(v in cs for v in rules[u])<=1 for u in c)
assert any(i in loc for i in initial)
# Exact Collatz-Wielandt certificate: 1.3*w < B*w < 1.4*w.
def mul(w):return [sum(k*w[j] for j,k in row) for row in rows]
w=[1]*m
for _ in range(400):w=mul(w)
v=mul(w)
assert all(13*x<10*y<14*x for x,y in zip(w,v))
print('Exact integer bound: 13/10 < Perron root < 14/10.')
# Verify the claimed characteristic polynomial by Newton identities.
P=[[int(i==j) for j in range(m)] for i in range(m)]
tr=[0];co=[1]
for k in range(1,m+1):
 P=[[sum(w*P[j][col] for j,w in rows[i]) for col in range(m)] for i in range(m)]
 tr.append(sum(P[i][i] for i in range(m)))
 t=-sum(co[k-i]*tr[i] for i in range(1,k+1));assert t%k==0;co.append(t//k)
assert co==D['dominant_characteristic_coefficients']
while co[-1]==0:co.pop()
assert len(co)==68
print('Characteristic polynomial = x^65 * P(x), with P monic of degree 67.')
# Strip exact factors (x-1)(x+1)^2; no irreducibility assertion.
for root in (1,-1,-1):
 quotient=[co[0]]
 for a in co[1:]:quotient.append(a+root*quotient[-1])
 assert quotient[-1]==0
 co=quotient[:-1]
assert co==D['reduced_polynomial_coefficients'] and len(co)==65
print('Verified: P(x)=(x-1)(x+1)^2 Q(x), Q monic of degree 64.')
# Numerical approximation only; theorem above uses exact arithmetic.
getcontext().prec=65
x=Decimal('1.327')
for _ in range(20):
 p=Decimal(co[0]);d=Decimal(0)
 for a in co[1:]:d=d*x+p;p=p*x+Decimal(a)
 x-=p/d
print('Numerical root:',x)
# Independent direct-string check of substitution counts.
counts=Counter(initial);direct=s
for step in range(15):
 assert len(direct)==sum(len(A[i])*v for i,v in counts.items())
 nxt=Counter()
 for i,v in counts.items():
  for j in rules[i]:nxt[j]+=v
 counts=nxt;direct=U(direct)
print('Direct-string cross-check: terms 26 through 40 agree.')
print('Conclusion: L[n+1]/L[n] converges to an irrational algebraic integer in (1.3,1.4).')
