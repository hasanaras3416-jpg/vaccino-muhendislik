"""Boru eksenlerinden düğüm-çubuk grafiği kurar -> out/frame_graph.json
Uçlar 25 mm içinde kümelenir; düğüm konumu kümedeki eksen doğrularının en küçük kareler kesişimi.
Bir düğüm başka bir borunun gövdesi üzerindeyse o boru o düğümde bölünür (T bağlantı)."""
import json, numpy as np
D = json.load(open("out/tubes.json"))
raw = [t for t in D["tubes"] if t["L"] > 40]
segs = [(np.array(t["a"]), np.array(t["b"])) for t in raw]
ends = []
for i,(a,b) in enumerate(segs):
    ends += [(i,0,a),(i,1,b)]
# kümeleme
clusters = []
for e in ends:
    for c in clusters:
        if any(np.linalg.norm(e[2]-x[2]) < 25 for x in c): c.append(e); break
    else: clusters.append([e])
# birleşen kümeler
merged = True
while merged:
    merged = False
    for i in range(len(clusters)):
        for j in range(i+1,len(clusters)):
            if any(np.linalg.norm(x[2]-y[2])<25 for x in clusters[i] for y in clusters[j]):
                clusters[i]+=clusters.pop(j); merged=True; break
        if merged: break
nodes = []
for c in clusters:
    A = np.zeros((3,3)); bv = np.zeros(3)
    mean = np.mean([x[2] for x in c],0)
    for (i,_,p) in c:
        a,b = segs[i]; n=(b-a)/np.linalg.norm(b-a); M=np.eye(3)-np.outer(n,n)
        A+=M; bv+=M@a
    A += 1e-3*np.eye(3); bv += 1e-3*mean
    nodes.append(np.linalg.solve(A,bv))
nodes = np.array(nodes)
end_node = {}
for k,c in enumerate(clusters):
    for (i,s,_) in c: end_node[(i,s)] = k
members = set()
for i,(a,b) in enumerate(segs):
    na, nb = end_node[(i,0)], end_node[(i,1)]
    pa, pb = nodes[na], nodes[nb]
    n = (pb-pa)/np.linalg.norm(pb-pa); L=np.linalg.norm(pb-pa)
    inner = []
    for k,p in enumerate(nodes):
        if k in (na,nb): continue
        t=(p-pa)@n
        if 5<t<L-5 and np.linalg.norm((p-pa)-t*n) < 6: inner.append((t,k))
    chain = [na]+[k for _,k in sorted(inner)]+[nb]
    for u,v in zip(chain[:-1],chain[1:]):
        members.add(tuple(sorted((u,v))))
members = sorted(members)
nodes_r = np.round(nodes,1)
tot = sum(np.linalg.norm(nodes[u]-nodes[v]) for u,v in members)
print("nodes", len(nodes), "elements", len(members), "centerline length", round(tot), "mm")
print("raw tubes (L>40):", len(raw), "sum raw", round(sum(t['L'] for t in raw)))
# simetri kontrolü
miss=0
for p in nodes:
    q=p*np.array([1,1,-1])
    if np.min(np.linalg.norm(nodes-q,axis=1))>3: miss+=1; print("asym node", np.round(p,1))
json.dump(dict(nodes=nodes_r.tolist(), members=[list(m) for m in members],
               tubes=[dict(a=nodes_r[end_node[(i,0)]].tolist(), b=nodes_r[end_node[(i,1)]].tolist()) for i in range(len(segs))],
               battery=D["battery"]), open("out/frame_graph.json","w"), indent=1)
for k,p in enumerate(nodes_r): print(k, p.tolist())

# --- kesişen (çapraz) çubuklar: eksenler <3 mm yaklaşıyorsa ortak düğüm ekle ---
nodes = list(nodes_r.astype(float)); members=[list(m) for m in members]
def closest(p1,p2,q1,q2):
    d1=p2-p1; d2=q2-q1; r=p1-q1
    a=d1@d1; e=d2@d2; f=d2@r; c=d1@r; b=d1@d2; den=a*e-b*b
    if den<1e-9: return None
    s=(b*f-c*e)/den; t=(a*f-b*c)/den
    return s,t,np.linalg.norm((p1+s*d1)-(q1+t*d2)), (p1+s*d1+q1+t*d2)/2
changed=True
while changed:
    changed=False
    for i in range(len(members)):
        for j in range(i+1,len(members)):
            a,b=members[i]; c,d=members[j]
            if len({a,b,c,d})<4: continue
            P=[np.array(nodes[k]) for k in (a,b,c,d)]
            r=closest(*P)
            if r is None: continue
            s,t,dist,X=r
            La=np.linalg.norm(P[1]-P[0]); Lc=np.linalg.norm(P[3]-P[2])
            if dist<3 and 20/La<s<1-20/La and 20/Lc<t<1-20/Lc:
                k=len(nodes); nodes.append(np.round(X,1))
                members[i]=[a,k]; members[j]=[c,k]; members+= [[k,b],[k,d]]
                print("crossing node", k, np.round(X,1), "members", (a,b),(c,d))
                changed=True; break
        if changed: break
json.dump(dict(nodes=[list(map(float,n)) for n in nodes], members=members,
               battery=D["battery"]), open("out/frame_graph.json","w"), indent=1)
print("final nodes", len(nodes), "members", len(members))
for m in members: print(m, nodes[m[0]], nodes[m[1]])
