import bpy,math,sys,random,os
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:];mode=A[0];W=int(A[1]);spp=int(A[2]);D=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;random.seed(4)
def mat(name,col,rough=.5,metal=0,emit=None,es=0,noise=None,trans=0,bump=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if trans:b.inputs['Transmission Weight'].default_value=trans
    if emit:b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=es
    if noise:
        col2,scale,stretch=noise
        tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=10;t.inputs['Roughness'].default_value=.65
        r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.38;r.color_ramp.elements[1].position=.68
        r.color_ramp.elements[0].color=(*col,1);r.color_ramp.elements[1].color=(*col2,1)
        l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs['Vector']);l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
        if bump:
            bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.004;l.new(t.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
def box(name,c,s,m,bev=.003,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot);o=bpy.context.object;o.name=name;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(m)
    if bev:
        d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=4
        for f in o.data.polygons:f.use_smooth=True
    return o

def area(loc,to,en,col,size):
    l=bpy.data.lights.new('a','AREA');l.energy=en;l.color=col;l.size=size;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);return l
def lathe(name,pts,m,x,y,z):
    N=64;v=[];f=[]
    for r,h in pts:v+=[(r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),h) for i in range(N)]
    for j in range(len(pts)-1):
        for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);[setattr(p,'use_smooth',True) for p in me.polygons];o=bpy.data.objects.new(name,me);o.location=(x,y,z);S.collection.objects.link(o);me.materials.append(m);return o
def torus(l,R_,r,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(location=l,major_radius=R_,minor_radius=r,rotation=rot,major_segments=64);o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def pic(name,file,w,h,loc,rot,rough=.6):
    me=bpy.data.meshes.new(name);me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);uv=me.uv_layers.new();[setattr(uv.data[i],'uv',c) for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)])]
    o=bpy.data.objects.new(name,me);o.location=loc;o.rotation_euler=rot;S.collection.objects.link(o)
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{D}/{file}');m.node_tree.links.new(t.outputs[0],n['Principled BSDF'].inputs['Base Color']);n['Principled BSDF'].inputs['Roughness'].default_value=rough;me.materials.append(m);return o
def world(c,s):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=s
def cam(loc,to,lens,focus,f):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=lens;c.clip_start=.02;c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=focus;return c
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.caustics_refractive=False;S.cycles.caustics_reflective=False
S.render.resolution_x=W;S.render.resolution_y=W*16//9;S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.5;S.render.image_settings.file_format='PNG'
def ren(n):S.render.filepath=f'{D}/r/{n}.png';bpy.ops.render.render(write_still=True)
wood=mat('wood',(.23,.1,.04),.42,noise=((.4,.2,.09),5,(1,10,10)),bump=.15);steel=mat('steel',(.62,.62,.62),.22,1);brass=mat('brass',(.62,.42,.15),.28,1)
def key(hx,hy,z,a,k,m,shape,teeth,lift):
    # one key: outline with cut teeth, a real hole, and long grooves milled into the blade
    import mathutils
    out=[]
    if shape=='round':
        n0=.36;out=[(.0085+.0145*math.cos(t),.0145*math.sin(t)) for t in [n0+i*(2*math.pi-2*n0)/40 for i in range(41)]]
    elif shape=='hex':
        for i in range(1,12):
            t=math.pi*i/6;r=.0155 if i%2 else .0138;out.append((.0085+r*math.cos(t),r*math.sin(t)))
        out=[(.0205,.0062)]+out+[(.0205,-.0062)]
    else:
        out=[(.0205,.0062),(.0195,.0115),(.0165,.0135)]+[(-.002+.0035*math.cos(t),.010+.0035*math.sin(t)) for t in [math.pi/2+i*math.pi/12 for i in range(7)]]+[(-.002+.0035*math.cos(t),-.010+.0035*math.sin(t)) for t in [math.pi+i*math.pi/12 for i in range(7)]]+[(.0165,-.0135),(.0195,-.0115),(.0205,-.0062)]
    bl=[(.0228,-.0062),(.0228,-.0052),(.0275,-.0052)];x=.0275
    for d in teeth:bl+=[(x+.0021,-.0052+d),(x+.0036,-.0052+d),(x+.0058,-.0052+max(0,d-.0022))];x+=.0060
    bl+=[(x+.0018,-.0045),(x+.0050,-.0002),(x+.0050,.0012),(x+.0018,.0052),(.0228,.0052),(.0228,.0062)]
    cu=bpy.data.curves.new('k','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.0011;cu.bevel_depth=.00022;cu.bevel_resolution=2
    for pts in(out+bl,[(.0040*math.cos(-t),.0040*math.sin(-t)) for t in [i*math.pi/14 for i in range(28)]]):
        sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);sp.use_cyclic_u=True
        for p,q in zip(sp.points,pts):p.co=(*q,0,1)
    o=bpy.data.objects.new('k',cu);S.collection.objects.link(o);bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);o=bpy.data.objects.new('key',me);S.collection.objects.link(o);me.materials.clear();me.materials.append(m)
    cut=[]
    for y,w in((.0032,.0015),(.0004,.0012)):
        bpy.ops.mesh.primitive_cube_add(size=1,location=((.0225+x+.01)/2,y,.00132));c=bpy.context.object;c.scale=(x+.01-.0225,w,.0018);cut.append(c)
    bpy.context.view_layer.update()
    for c in cut:
        md=o.modifiers.new('g','BOOLEAN');md.object=c;md.operation='DIFFERENCE';md.solver='EXACT';c.hide_render=True
    e=bpy.data.objects.new('ke',None);S.collection.objects.link(e)
    for c in cut:c.parent=o
    o.scale=(k,)*3;o.location=(hx,hy,z+.0014*k+lift);o.rotation_mode='XYZ';o.rotation_euler=(0,math.atan2(lift,.06*k),a);bpy.context.view_layer.update();return o
def keys(kx,ky,z,k=1,tagged=False):
    R_=.0235*k;A_=[(-2.92,'round',brass,(.0034,.0012,.0040,.0022,.0036)),(-2.02,'hex',steel,(.0016,.0040,.0024,.0042,.0014)),(-1.12,'square',steel,(.0038,.0022,.0010,.0036,.0028))]
    for a,sh,m,te in A_:key(kx+R_*math.cos(a),ky+R_*math.sin(a),z,a,k,m,sh,te,.0036*k)
    ho=[a for a,*_ in A_]+([-.12] if tagged else [])
    cu=bpy.data.curves.new('ring','CURVE');cu.dimensions='3D';cu.bevel_depth=.00125*k;cu.bevel_resolution=6;sp=cu.splines.new('POLY');N=240;sp.points.add(N-1);sp.use_cyclic_u=True
    hi,lo=z+.0078*k,z+.0014*k
    for i in range(N):
        t=-math.pi+2*math.pi*i/N;h=hi
        for a in ho:
            d=(t-a+math.pi)%(2*math.pi)-math.pi
            if -.17<d<=.62:
                u=(d+.17)/.34 if d<.17 else max(0,(.62-d)/.40) if d>.22 else 1
                u=min(1,u);h=hi-(hi-lo)*(u*u*(3-2*u))
        sp.points[i].co=(kx+R_*math.cos(t),ky+R_*math.sin(t),h,1)
    o=bpy.data.objects.new('ring',cu);S.collection.objects.link(o);cu.materials.append(steel)
    if tagged:
        a=-.12;hx,hy=kx+R_*math.cos(a),ky+R_*math.sin(a);c=bpy.data.curves.new('tag','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.0013;c.bevel_depth=.0004;c.bevel_resolution=3
        x0,x1,h,r=-.0075,.041,.0118,.004;pts=[(cx+r*math.cos(t0+i*math.pi/12),cy+r*math.sin(t0+i*math.pi/12)) for cx,cy,t0 in((x1-r,h-r,0),(x0+r,h-r,math.pi/2),(x0+r,-h+r,math.pi),(x1-r,-h+r,1.5*math.pi)) for i in range(7)]
        for q in(pts,[(.0036*math.cos(-i*math.pi/14),.0036*math.sin(-i*math.pi/14)) for i in range(28)]):
            sp=c.splines.new('POLY');sp.points.add(len(q)-1);sp.use_cyclic_u=True
            for p,w in zip(sp.points,q):p.co=(*w,0,1)
        c.materials.append(mat('tg',(.012,.115,.065),.4));o=bpy.data.objects.new('tag',c);S.collection.objects.link(o);o.scale=(k,)*3;lf=.0036*k;o.location=(hx,hy,z+.0017*k+lf);o.rotation_euler=(0,math.atan2(lf,.036*k),a+.18)
        p=pic('tl','tag.png',.0325,.0159,(0,0,0),(0,0,0),.4);p.parent=o;p.location=(.0225,0,.00178);p.rotation_euler=(-math.pi/2,0,0)

if mode=='shut':
    cols=[(.62,.09,.07),(.75,.42,.07),(.75,.66,.5),(.07,.28,.4),(.6,.24,.09),(.1,.33,.2),(.5,.1,.28)];ms=[mat('q%d'%i,c,.75) for i,c in enumerate(cols)]
    box('w',(0,1.2,1),(5,.1,4),mat('w',(.16,.3,.27),.85))
    for r in range(5):
        z=.62+r*.27;box('sh',(0,1.0,z),(2.6,.32,.022),wood)
        for k in range(9):
            for j in range(random.randint(4,6)):box('f',(-1.12+k*.28+random.uniform(-.006,.006),.98,z+.03+j*.033),(.24,.26,.03),random.choice(ms),.011)
    box('c',(0,0,.55),(3,.7,.05),wood,.006)
    lathe('g',[(0,0),(.027,0),(.034,.09),(.032,.09),(.026,.004),(0,.004)],steel,.165,.02,.575);keys(.0,-.15,.575,1.5,True)
    box('led',(-.17,-.02,.587),(.17,.23,.022),mat('red',(.45,.03,.03),.6),.003,(0,0,.25));box('lp',(-.165,-.02,.5865),(.166,.224,.017),mat('pg',(.85,.8,.68),.9),.001,(0,0,.25))
    F=area((-.5,-.9,1.7),(0,-.05,.6),9,(1,.78,.5),.35);Ls=[area((x,.35,1.95),(x,1.0,1.0),15,(1,.72,.42),.3) for x in(-.62,.62,0)];world((.05,.075,.13),.42)
    cam((.0,-.88,.80),(0,.02,.70),52,.80,3.5)
    for i in range(4):
        for j,l in enumerate(Ls):l.energy=15 if j>=i else 0
        F.energy=(9,7,5,.9)[i]
        if i<4:ren(f'shut{i}')
if mode=='door':
    cols=[(.62,.09,.07),(.8,.45,.07),(.75,.66,.5),(.07,.3,.42),(.6,.24,.09),(.1,.36,.22),(.55,.1,.3)];ms=[mat('q%d'%i,c,.75) for i,c in enumerate(cols)]
    wl=mat('w',(.33,.42,.36),.85,noise=((.27,.35,.3),3,(1,1,1)))
    # front wall with an open doorway, seen from behind the counter
    for x in(-1.52,1.52):box('wl',(x,3,2),(2,.14,4),wl,0)
    box('wt',(0,3,3.1),(1.04,.139,1.8),wl,0);box('ce',(0,1.5,3.3),(6,3.4,.05),mat('ce',(.6,.55,.47),.9),0)
    fr=mat('fr',(.28,.12,.05),.5)
    for x in(-.52,.52):box('fr',(x,2.93,1.1),(.07,.2,2.2),fr,.005)
    box('ft',(0,2.93,2.2),(1.1,.2,.07),fr,.005)
    box('fl',(0,1.5,-.01),(6,3.4,.02),mat('fl',(.42,.36,.29),.35,noise=((.36,.3,.24),6,(1,1,1))),0)
    box('mat',(0,2.5,.008),(.7,.4,.014),mat('mt',(.35,.06,.05),.95),.004)
    box('st',(0,6,-.06),(9,6,.02),mat('st',(.5,.43,.34),.9),0)
    box('o1',(-1.1,8,1.3),(2.4,.2,2.6),mat('o1',(.75,.42,.2),.8),0);box('o2',(1.3,8,1.3),(2.3,.2,2.6),mat('o2',(.25,.45,.5),.8),0);box('aw',(0,7.4,2.0),(5,1.2,.05),mat('aw',(.65,.12,.08),.8),0,(-.3,0,0))
    for sx in(-1,1):
        for r in range(6):
            z=.45+r*.32;box('sh',(sx*1.02,1.9,z),(.4,1.9,.025),wood)
            for k in range(6):
                for j in range(random.randint(4,7)):box('f',(sx*1.0,1.12+k*.31,z+.032+j*.035),(.32,.26,.032),random.choice(ms),.012)
    box('c',(0,.62,.86),(2.6,.55,.05),wood,.006);lathe('g',[(0,0),(.027,0),(.034,.09),(.032,.09),(.026,.004),(0,.004)],steel,.23,.62,.885)
    for j in range(3):box('sa',(-.17,.62,.902+j*.034),(.34,.24,.031),ms[(3,1,6)[j]],.012,(0,0,(.03,-.05,.04)[j]))
    l=bpy.data.lights.new('s','SUN');l.energy=5;l.color=(1,.86,.66);l.angle=.02;o=bpy.data.objects.new('s',l);o.rotation_euler=(math.radians(-52),0,math.radians(14));S.collection.objects.link(o)
    area((0,1.0,2.7),(0,1.8,.6),26,(1,.8,.56),.9);world((.62,.75,.95),.75)
    cam((0,-.75,1.45),(0,3,1.22),42,1.5,2.6);ren('door')
