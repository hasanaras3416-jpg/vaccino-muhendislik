import subprocess,re,json,sys,os
YUK={"L1_yanal_dikey":[1260,-560,2035],"L2_fren_boyuna":[2250,0,500]}
for f in sorted(x for x in os.listdir(".") if x.endswith(".step") and (len(sys.argv)<2 or x.startswith(sys.argv[1]))):
    txt=subprocess.run(["cad","step","solve",f],capture_output=True,text=True).stdout
    sabit=[];delik=[]
    for m in re.finditer(r"(\S+/face \d+)\s+([\d.]+) mm\^2\s+at \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)\s+(\w+)",txt):
        ref,a,x,y,z,tip=m.group(1),float(m.group(2)),*map(float,m.group(3,4,5)),m.group(6)
        if tip=="plane" and (abs(abs(x)-180)<1e-3 or abs(z+215)<1e-3): sabit.append(ref)
        if tip=="cylinder" and abs(y-15)<0.5 and abs(z-32)<0.5 and a<400: delik.append(ref)
    assert len(delik)==2 and len(sabit)==3,(f,delik,sabit)
    for yn,v in YUK.items():
        ad=f[:-5]+"__"+yn
        st={"fixtures":[{"faces":sabit,"type":"fixed"}],"loads":[{"faces":delik,"type":"force","vector_N":v}],
            "material":{"name":"6061-T6","E_MPa":68900,"nu":0.33,"yield_MPa":240,"density_t_per_mm3":2.7e-9},
            "mesh":{"size_mm":2.5},"margin":2}
        json.dump(st,open(f"calisma_{ad}.json","w"),indent=1)
        r=subprocess.run(["cad","step","solve",f,"--study",f"calisma_{ad}.json","--out",f"sonuc_{ad}","--json"],capture_output=True,text=True)
        print(ad, r.returncode, r.stderr[-300:] if r.returncode not in (0,1) else "", flush=True)
