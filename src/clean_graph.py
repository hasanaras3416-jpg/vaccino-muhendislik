"""Düğüm koordinatlarını temizler: Z simetrisi (ayna çiftleri ortalanır), 5 mm katına ≤2 mm yakın
değerler o kata oturtulur, çapraz kesişim düğümleri yeniden kesişimden hesaplanır."""
import json, numpy as np
G=json.load(open("out/frame_graph.json")); N=np.array(G["nodes"],dtype=float); M=G["members"]
# ayna eşleşmesi
mir=[int(np.argmin(np.linalg.norm(N-p*[1,1,-1],axis=1))) for p in N]
S=N.copy()
for i,j in enumerate(mir):
    if np.linalg.norm(N[j]-N[i]*[1,1,-1])<15:
        S[i]=(N[i]+N[j]*[1,1,-1])/2
    if abs(S[i][2])<8: S[i][2]=0
def snap(v):
    r=5*round(v/5); return float(r) if abs(v-r)<=1.5 else round(float(v),1)
S=np.vectorize(snap, otypes=[float])(S)
# kesişim / T düğümleri: 24,26 X-diyagonal üstünde; 27 ve 48 kesişim
def onseg(p,a,b):
    d=b-a; t=(p-a)@d/(d@d); return a+t*d
S[48]=[1650,0,0]
for k,(a,b) in {24:(17,36),26:(22,18)}.items():   # T uçları kendi diyagonalinde (1150,±600)->(2150,∓600)
    pass
# 24 ve 26: (1150,600)->(1650,0) diyagonalinin devamı üstünde: z = 600-1.2(x-1150)
x=(N[24][0]+N[26][0])/2
S[24]=[x,0,-600+1.2*(x-1150)]; S[26]=[x,0,600-1.2*(x-1150)]
# 27: 26->27->28 ve 24->27->25 kesişimi
def inter(p1,p2,q1,q2):
    d1=p2-p1; d2=q2-q1; A=np.c_[d1,-d2]; st=np.linalg.lstsq(A,q1-p1,rcond=None)[0]; return (p1+st[0]*d1+q1+st[1]*d2)/2
S[27]=inter(S[26],S[28],S[24],S[25])
for i in range(len(S)):
    for j in range(len(S)):
        pass
json.dump(dict(nodes=np.round(S,2).tolist(), members=M, battery=G["battery"]), open("out/frame_graph_clean.json","w"), indent=1)
print("max shift", np.abs(S-N).max().round(2))
for i,(a,b) in enumerate(zip(N,S)):
    if np.abs(a-b).max()>1.5: print(i, a, "->", np.round(b,1))
print("27:",S[27], " 24:",S[24]," 26:",S[26])
