import sys,glob,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sab import entities
from govde import typ
def P(e): return [x[1] for x in e if x[0]=="p"]
def govde_yuzleri(path):
    ents,_=entities(open(path,"rb").read()); T=[typ(e) for e in ents]
    def pt(v): return [x[1] for x in ents[P(ents[v])[-1]] if x[0]=="pos"][0]
    out=[]
    for bi,t in enumerate(T):
        if t!="body": continue
        faces=[]
        lump=P(ents[bi])[2]
        while lump>=0:
            sh=P(ents[lump])[3]
            while sh>=0:
                f=P(ents[sh])[4]
                while f>=0:
                    pf=P(ents[f]); loops=[]; lp=pf[3]
                    while lp>=0:
                        c0=P(ents[lp])[3]; c=c0; edges=[]
                        for _ in range(10000):
                            pc=P(ents[c]); ed=P(ents[pc[5]]); edges.append((ed[2],ed[3],T[ed[5]] if ed[5]>=0 else "?"))
                            c=pc[2]
                            if c==c0 or c<0: break
                        # zincirle
                        vs=[edges[0][0],edges[0][1]] if len(edges)>1 and edges[0][1] in edges[1][:2] else [edges[0][1],edges[0][0]]
                        for a,b,_ in edges[1:-1]:
                            vs.append(b if a==vs[-1] else a)
                        loops.append(dict(v=[pt(v) for v in vs],curves=sorted(set(e[2] for e in edges))))
                        lp=P(ents[lp])[2]
                    faces.append(dict(surf=T[pf[6]],loops=loops))
                    f=pf[2]
                sh=P(ents[sh])[2]
            lump=P(ents[lump])[2]
        out.append(dict(i=bi,faces=faces))
    return out
if __name__=="__main__":
    r=govde_yuzleri(sys.argv[1])
    for g in r:
        if len(g["faces"])>=4:
            print(g["i"],len(g["faces"]),set(f["surf"] for f in g["faces"]),set(c for f in g["faces"] for l in f["loops"] for c in l["curves"]))
