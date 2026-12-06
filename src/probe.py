import build123d as bd
shp = bd.import_step("input/sase_dolu.step")
frame = max(shp.solids(), key=lambda s: s.volume)
for f in frame.faces():
    if f.geom_type != bd.GeomType.CYLINDER:
        bb=f.bounding_box()
        print(f.geom_type.name, round(f.area), [round(v) for v in (bb.min.X,bb.min.Y,bb.min.Z,bb.max.X,bb.max.Y,bb.max.Z)])
for s in shp.solids()[1:3]:
    for f in s.faces():
        bb=f.bounding_box(); print("small", f.geom_type.name, round(f.area), [round(v) for v in (bb.min.X,bb.min.Y,bb.min.Z,bb.max.X,bb.max.Y,bb.max.Z)])
