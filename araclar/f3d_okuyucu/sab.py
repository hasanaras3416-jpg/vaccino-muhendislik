import struct,sys
def tokens(b):
    i=b.index(b"ASM BinaryFile4")+15+16
    # header: 4 ints? read generic
    out=[]
    while i<len(b):
        t=b[i]; i+=1
        if t in (4,):  out.append(("i",struct.unpack_from("<i",b,i)[0])); i+=4
        elif t==12: out.append(("p",struct.unpack_from("<i",b,i)[0])); i+=4
        elif t==6: out.append(("d",struct.unpack_from("<d",b,i)[0])); i+=8
        elif t==7 or t==13 or t==14: n=b[i]; out.append(({7:"s",13:"id",14:"sub"}[t],b[i+1:i+1+n].decode("latin1"))); i+=1+n
        elif t==8: n=struct.unpack_from("<H",b,i)[0]; out.append(("s",b[i+2:i+2+n].decode("latin1"))); i+=2+n
        elif t==9: n=struct.unpack_from("<I",b,i)[0]; out.append(("s",b[i+4:i+4+n].decode("latin1"))); i+=4+n
        elif t in (19,20): out.append(("v" if t==20 else "pos",struct.unpack_from("<3d",b,i))); i+=24
        elif t==17: out.append(("end",None))
        elif t in (10,11): out.append(("b",t))
        elif t==21: out.append(("enum",struct.unpack_from("<i",b,i)[0])); i+=4
        elif t==15: out.append(("{",None))
        elif t==16: out.append(("}",None))
        elif t==2: out.append(("c",b[i])); i+=1
        elif t==3: out.append(("sh",struct.unpack_from("<h",b,i)[0])); i+=2
        elif t==5: out.append(("f",struct.unpack_from("<f",b,i)[0])); i+=4
        else: out.append(("?",t)); break
    return out
def entities(b):
    tk=tokens(b); ents=[]; cur=[]
    for t in tk:
        cur.append(t)
        if t[0]=="end": ents.append(cur); cur=[]
    return ents,tk
if __name__=="__main__":
    b=open(sys.argv[1],"rb").read()
    ents,tk=entities(b)
    print(len(ents), tk[-1])
    from collections import Counter
    c=Counter("-".join(x[1] for x in e if x[0] in("id","sub"))[:40] for e in ents); print(c.most_common(30))
