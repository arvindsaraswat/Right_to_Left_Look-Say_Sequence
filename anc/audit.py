"""Right-to-left rule; separate implementation; Python standard library. Not independent human review.
Usage: python audit.py [certificate.json]
Checks an annihilating polynomial, not its minimality or irreducibility.
"""
import json, sys, hashlib
from pathlib import Path

def require(ok, message):
    if not ok:
        raise ValueError(message)

def transform(word):
    word = word[::-1]
    output = []
    pos = 0
    while pos < len(word):
        end = pos + 1
        while end < len(word) and word[end] == word[pos]:
            end += 1
        output.extend(str(end-pos))
        output.append(word[pos])
        pos = end
    return ''.join(output)

def audit(path):
    raw = Path(path).read_bytes()
    data = json.loads(raw)
    blocks, rules, initial = (data[k] for k in ('atoms','rules','initial'))
    size = len(blocks)
    require(size == 158 and len(set(blocks)) == size, 'block catalogue')
    require(all(isinstance(b,str) and b and set(b)<=set('123') for b in blocks), 'block strings')
    require(len(rules)==size and all(r for r in rules), 'nonempty replacement rules')
    require(all(type(j)==int and 0<=j<size for r in rules+[initial] for j in r), 'indices')
    word='1'
    for _ in range(25): word=transform(word)
    require(word==''.join(blocks[j] for j in initial), 'seed decomposition')
    for i in range(size):
        require(transform(blocks[i])==''.join(blocks[j] for j in rules[i]), f'rule {i}')
    # Simultaneous fixed-point closure, rather than the original queue algorithm.
    allowed={(a,b) for r in rules+[initial] for a,b in zip(r,r[1:])}
    while True:
        expanded=allowed|{(rules[b][-1],rules[a][0]) for a,b in allowed}
        if expanded==allowed: break
        allowed=expanded
    require(all(blocks[a][-1]!=blocks[b][0] for a,b in allowed),'boundary collision')
    print('String identities and closed boundaries: PASS;',len(allowed),'pairs')
    # Transitive closure with integer bitsets; SCCs by mutual reachability.
    # OR combines the reflexive bit with the distinct outgoing-neighbour bits.
    reach=[(1<<i) | sum(1<<j for j in set(rules[i])) for i in range(size)]
    for k in range(size):
        for i in range(size):
            if reach[i] & (1<<k): reach[i] |= reach[k]
    remaining=set(range(size)); components=[]
    while remaining:
        i=min(remaining)
        c={j for j in remaining if reach[i]&(1<<j) and reach[j]&(1<<i)}
        components.append(sorted(c)); remaining-=c
    components.sort(key=len,reverse=True)
    require(list(map(len,components))==[132,8]+[1]*18,'component sizes')
    core=components[0]; index={v:i for i,v in enumerate(core)}; n=len(core)
    B=[[rules[j].count(i) for j in core] for i in core]
    require(any(j in index for j in initial),'dominant component absent from seed')
    for c in components[1:]:
        require(all(sum(rules[j].count(i) for i in c)<=1 for j in c),'other component bound')
    # Prove primitivity by finding a positive power via Boolean matrix squaring.
    masks=[sum(1<<j for j in range(n) if B[i][j]) for i in range(n)]
    exponent=1; full=(1<<n)-1
    while not all(row==full for row in masks) and exponent<4096:
        new=[]
        for row in masks:
            combined=0
            for j in range(n):
                if row&(1<<j): combined |= masks[j]
            new.append(combined)
        masks=new; exponent*=2
    require(all(row==full for row in masks),'positive matrix power not found')
    print('SCC structure: PASS; B^'+str(exponent)+' is entrywise positive')
    sparse=[[(j,b) for j,b in enumerate(row) if b] for row in B]
    def times(v):return [sum(b*v[j] for j,b in row) for row in sparse]
    w=[1]*n
    for _ in range(250):w=times(w)
    bw=times(w)
    require(all(x>0 and 13*x<10*y<14*x for x,y in zip(w,bw)),'exact Perron bounds')
    print('Exact bound 13/10 < lambda < 14/10: PASS')
    # Horner evaluation of the supplied polynomial at B, not Newton traces.
    coeff=data['dominant_characteristic_coefficients']
    require(len(coeff)==n+1 and coeff[0]==1,'monic polynomial format')
    H=[[int(i==j) for j in range(n)] for i in range(n)]
    for c in coeff[1:]:
        H=[[sum(b*H[k][j] for k,b in sparse[i]) + (c if i==j else 0)
            for j in range(n)] for i in range(n)]
    require(not any(any(row) for row in H),'polynomial does not annihilate B')
    # Strip zeros and divide by (x-1)(x+1)^2 exactly.
    p=coeff[:]; zeros=0
    while p[-1]==0:p.pop();zeros+=1
    for root in (1,-1,-1):
        q=[p[0]]
        for c in p[1:]:q.append(c+root*q[-1])
        require(q.pop()==0,'claimed linear factor');p=q
    require(zeros==65 and len(p)==65,'degree bound')
    print('Exact polynomial annihilation and degree <=64: PASS')
    # Check full block order, stronger than comparing lengths alone.
    indices=initial[:]
    for step in range(9):
        require(word==''.join(blocks[j] for j in indices),'ordered direct evolution')
        word=transform(word)
        indices=[child for parent in reversed(indices) for child in rules[parent]]
    print('Full-string ordered evolution: terms 26 through 34 PASS')
    print('Certificate SHA-256:',hashlib.sha256(raw).hexdigest())
    print('RESULT: certificate supports convergence and irrationality for seed 1.')

if __name__=='__main__':
    audit(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('certificate.json'))
