import sys,glob,json,numpy as np
sys.path.insert(0,"sab"); from sab import entities
RANK={"body":0,"lump":1,"shell":2,"face":3,"loop":4,"coedge":5,"edge":6,"vertex":7,"point":8,"transform":9}
def typ(e):
    ids=[x[1] for x in e if x[0] in("id","sub")]
    return ids[-1] if ids else "?"
def govdeler(path):
    b=open(path,"rb").read(); ents,_=entities(b)
    T=[typ(e) for e in ents]
    res=[]
    for bi,t in enumerate(T):
        if t!="body": continue
        seen=set(); st=[bi]; pts=[]; tr=None
        while st:
            k=st.pop()
            if k in seen: continue
            seen.add(k); r=RANK.get(T[k],99)
            if T[k]=="point": pts+= [x[1] for x in ents[k] if x[0]=="pos"]
            if T[k]=="transform" and tr is None: tr=[x for x in ents[k] if x[0] in("v","pos","d")]
            for x in ents[k]:
                if x[0]=="p" and 0<=x[1]<len(T):
                    if RANK.get(T[x[1]],99)>r or (RANK.get(T[x[1]],99)==r and T[k]!="body" and r<9) or (T[k]=="coedge" and T[x[1]]=="edge") : st.append(x[1])
                    elif T[k]=="body" and T[x[1]]=="transform": st.append(x[1])
        nf=sum(1 for k in seen if T[k]=="face")
        res.append(dict(i=bi,pts=np.array(pts),nface=nf,tr=tr))
    return res
if __name__=="__main__":
    for g in govdeler(sys.argv[1]):
        p=g["pts"]
        if len(p)==0: print(g["i"],"bos"); continue
        print(g["i"],g["nface"],len(p),"min",p.min(0).round(1),"max",p.max(0).round(1), "tr" if g["tr"] else "")
