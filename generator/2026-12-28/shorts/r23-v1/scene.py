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
# shutter: ribbed steel, worn blue paint
sm=mat('shutter',(.035,.13,.19),.42,.35,noise=((.13,.2,.23),5,(1,1,.35)),bump=.25)
P=.075;R=16;v=[];f=[]
for i in range(int(2.6/P*R)+1):
    z=i*P/R;k=(i%R)/R;y=-.017*math.sin(math.pi*min(1,k/.82)) if k<.82 else 0
    v+=[(-1.3,y,z),(1.3,y,z)]
    if i:a=2*i;f.append((a-2,a-1,a+1,a))
me=bpy.data.meshes.new('sh');me.from_pydata(v,[],f);[setattr(p,'use_smooth',True) for p in me.polygons];sh=bpy.data.objects.new('sh',me);S.collection.objects.link(sh);me.materials.append(sm)
bar=box('bar',(0,-.012,.03),(2.6,.05,.07),mat('bar',(.09,.1,.1),.45,.7,noise=((.2,.13,.08),9,(1,1,1))));bar.parent=sh
h=box('handle',(-.16,-.045,.075),(.13,.02,.022),mat('hnd',(.25,.25,.25),.3,1));h.parent=sh
# street, walls
wall=mat('wall',(.33,.27,.2),.9,noise=((.18,.15,.12),6,(1,1,1)),bump=.5)
box('wl',(-.98,-.05,1.3),(1,.24,2.8),wall);box('wr',(.98,-.05,1.3),(1,.24,2.8),wall)
box('fl',(0,-1,-.05),(6,5,.1),mat('fl',(.12,.115,.11),.8,noise=((.22,.21,.2),8,(1,1,1)),bump=.6))
# lit shop behind the shutter
box('back',(0,1.25,1.3),(3,.05,2.8),mat('bk',(.75,.62,.42),.8))
wood=mat('wood',(.25,.12,.05),.5,noise=((.4,.21,.09),4,(1,9,9)))
cols=[(.7,.08,.06),(.9,.55,.08),(.05,.3,.5),(.85,.8,.7),(.1,.42,.22),(.65,.2,.4),(.9,.32,.1)]
cm=[mat(f'c{i}',c,.5) for i,c in enumerate(cols)]
for r in range(7):
    z=.2+r*.3;box('sf',(0,1.02,z),(1.6,.36,.025),wood)
    x=-.72
    while x<.7:
        w=random.uniform(.07,.16);hh=random.uniform(.1,.23);box('bx',(x+w/2,1.0,z+.013+hh/2),(w-.008,.24,hh),random.choice(cm));x+=w
L=bpy.data.lights.new('in','AREA');L.energy=46;L.color=(1,.72,.42);L.shape='RECTANGLE';L.size=1.3;L.size_y=.5;lo=bpy.data.objects.new('in',L);lo.location=(0,.55,2.2);S.collection.objects.link(lo)
# stool top, parcel, phone
top=.52;TY=-.92
box('stool',(0,TY,top-.02),(.62,.34,.04),mat('st',(.19,.085,.035),.45,noise=((.33,.17,.075),5,(1,10,10)),bump=.15),.006)
box('parcel',(.0,TY+.075,top+.055),(.21,.08,.11),mat('pc',(.36,.21,.1),.85,noise=((.42,.26,.14),30,(1,1,8))),.002)
box('tape',(.0,TY+.0745,top+.0555),(.035,.0815,.1112),mat('tp',(.5,.36,.2),.25),.002)
pw,phh,pt=.084,.176,.008;ang=math.radians(-13)
e=bpy.data.objects.new('ph',None);S.collection.objects.link(e);e.location=(-.004,TY-.012,top+.001);e.rotation_euler=(ang,0,math.radians(-4))
body=box('body',(0,0,phh/2),(pw,pt,phh),mat('body',(.012,.012,.014),.22,.7),.0038);body.parent=e
sw,shh=pw-.006,phh-.007
me=bpy.data.meshes.new('scr');me.from_pydata([(-sw/2,-pt/2-.0003,(phh-shh)/2),(sw/2,-pt/2-.0003,(phh-shh)/2),(sw/2,-pt/2-.0003,(phh+shh)/2),(-sw/2,-pt/2-.0003,(phh+shh)/2)],[],[(0,1,2,3)])
uv=me.uv_layers.new();[setattr(uv.data[i],'uv',c) for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)])]
sc=bpy.data.objects.new('scr',me);S.collection.objects.link(sc);sc.parent=e
m=bpy.data.materials.new('scr');m.use_nodes=True;n=m.node_tree.nodes;b=n['Principled BSDF'];tx=n.new('ShaderNodeTexImage');b.inputs['Base Color'].default_value=(.004,.004,.005,1);b.inputs['Roughness'].default_value=.12
m.node_tree.links.new(tx.outputs[0],b.inputs['Emission Color']);me.materials.append(m);sb=b
def screen(k):tx.image=bpy.data.images.load(f'{D}/s{k}.png',check_existing=True);sb.inputs['Emission Strength'].default_value=1.5 if k else 0;glow.energy=.55 if k else 0
G=bpy.data.lights.new('g','AREA');G.shape='RECTANGLE';G.size=.075;G.size_y=.16;G.color=(.62,.9,1);glow=G;go=bpy.data.objects.new('g',G);go.parent=e;go.location=(0,-.012,phh/2);go.rotation_euler=(math.radians(90),0,0);S.collection.objects.link(go);go.visible_camera=False;go.visible_glossy=False
# chai glass and padlock with keys
def lathe(name,pts,m,x,y,z):
    N=48;v=[];f=[]
    for r,h in pts:v+=[(r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),h) for i in range(N)]
    for j in range(len(pts)-1):
        for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);[setattr(p,'use_smooth',True) for p in me.polygons];o=bpy.data.objects.new(name,me);o.location=(x,y,z);S.collection.objects.link(o);me.materials.append(m)
steel2=mat('st2',(.62,.62,.62),.22,1);gl=mat('glass',(1,1,1),.03,trans=1);chai=mat('chai',(.42,.2,.08),.25)
gx,gy=.088,TY-.03
lathe('g',[(0,.0),(.021,.0),(.022,.004),(.026,.072),(.0245,.072),(.0205,.006),(0,.006)],steel2,gx,gy,top)
lathe('t',[(0,.0065),(.0202,.0065),(.0232,.05),(0,.05)],chai,gx,gy,top)
brass=mat('brass',(.62,.42,.15),.3,1);steel=mat('steel',(.6,.6,.6),.25,1)
kx,ky=-.092,TY-.05
box('lock',(kx,ky,top+.011),(.044,.036,.02),brass,.004,(0,0,.4))
bpy.ops.mesh.primitive_torus_add(location=(kx-.012,ky+.028,top+.011),major_radius=.015,minor_radius=.0035,rotation=(0,0,.4));bpy.context.object.data.materials.append(steel);bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_torus_add(location=(kx+.045,ky-.03,top+.003),major_radius=.013,minor_radius=.0011);bpy.context.object.data.materials.append(steel);bpy.ops.object.shade_smooth()
for a in(.5,-.25):
    c,s=math.cos(a-2.4),math.sin(a-2.4);x0,y0=kx+.045,ky-.03
    box('kh',(x0+c*.02,y0+s*.02,top+.003),(.018,.016,.002),steel,.001,(0,0,a-2.4));box('kb',(x0+c*.042,y0+s*.042,top+.003),(.03,.006,.002),steel,.0005,(0,0,a-2.4))
# night street light
def area(loc,to,en,col,size):
    l=bpy.data.lights.new('a','AREA');l.energy=en;l.color=col;l.size=size;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
area((-1.3,-1.9,2.6),(0,0,.8),42,(1,.7,.4),.25);area((1.6,-2.4,1.9),(0,-.6,.6),12,(.4,.6,1),.9)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.035,.07,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.location=(.0,-1.42,.70);co.rotation_euler=(Vector((0,-.92,.632))-co.location).to_track_quat('-Z','Y').to_euler()
c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=74;c.clip_start=.02;c.dof.use_dof=True;c.dof.aperture_fstop=5.6
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.cycles.caustics_refractive=False;S.cycles.caustics_reflective=False
S.render.resolution_x=W;S.render.resolution_y=W*16//9;S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.5
S.render.image_settings.file_format='PNG'
NEAR,FAR=.49,1.38
def ren(name,z,k,focus):
    sh.location.z=z;lo.data.energy=46 if z>.02 else 0;screen(k);c.dof.focus_distance=focus;S.render.filepath=f'{D}/r/{name}.png';bpy.ops.render.render(write_still=True)
if mode=='test':ren('t0',.72,0,FAR);ren('t3',0,3,NEAR)
if mode=='shut':
    N=30
    for i in range(N):x=i/(N-1);ren(f'a{i:03d}',.78*(1-x**1.9),0,FAR)
if mode=='rack':
    N=14
    for i in range(1,N+1):x=i/N;x=x*x*(3-2*x);ren(f'b{i:03d}',0,1,1/((1-x)/FAR+x/NEAR))
if mode=='still':
    ren('k0',0,0,FAR);ren('k1',0,1,NEAR);ren('k2',0,2,NEAR);ren('k3',0,3,NEAR)
