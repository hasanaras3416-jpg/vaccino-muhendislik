import json, numpy as np
G=json.load(open("out/frame_graph.json")); N=np.array(G["nodes"]); M=G["members"]
# overlap check: collinear members sharing span
L=[np.linalg.norm(N[b]-N[a]) for a,b in M]
ov=0
for i,(a,b) in enumerate(M):
    for j,(c,d) in enumerate(M):
        if j<=i: continue
        n=(N[b]-N[a])/L[i]
        def dist(p): v=p-N[a]; return np.linalg.norm(v-(v@n)*n)
        if dist(N[c])<3 and dist(N[d])<3:
            tc=(N[c]-N[a])@n; td=(N[d]-N[a])@n
            if max(min(tc,td),0) < min(max(tc,td),L[i])-1: ov+=1; print("overlap",M[i],M[j])
print("overlaps",ov, "sum", round(sum(L)))
for (a,b),l in sorted(zip(M,L), key=lambda x:-x[1])[:10]: print(a,b,N[a],N[b],round(l))
# extras
ex=[i for i,p in enumerate(N) if i in (6,16,21,23)]
print("extra rods", [ (m, round(l)) for m,l in zip(M,L) if m[0] in ex or m[1] in ex])
