# Blender Cycles ile önizleme ve son görseller
import bpy,numpy as np,math
from mathutils import Vector,Matrix
def srgb(h):
    h=h.lstrip('#');c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global MT;MT={}
MT={}
def mat(name='boya',rough=.52,sss=.12,coat=0.,**k):
    key=(name,rough,sss,coat)
    if key in MT:return MT[key]
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    a=n.new('ShaderNodeAttribute');a.attribute_name='Col';l.new(a.outputs['Color'],b.inputs['Base Color'])
    g=n.new('ShaderNodeAttribute');g.attribute_name='gl';r=n.new('ShaderNodeMapRange');r.inputs[3].default_value=rough;r.inputs[4].default_value=.06;l.new(g.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],b.inputs['Roughness'])
    b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.1,.045,.03);b.inputs['Subsurface Scale'].default_value=.35;b.inputs['Coat Weight'].default_value=coat
    b.inputs['Sheen Weight'].default_value=k.get('sheen',.12);b.inputs['Sheen Roughness'].default_value=.4
    MT[key]=m;return m
def obj(V,N,F,C,gl=None,name='o',M=None,smooth=True):
    P=np.stack([V[:,0],-V[:,2],V[:,1]],1);me=bpy.data.meshes.new(name);me.from_pydata(P.tolist(),[],np.asarray(F).tolist())
    c=me.color_attributes.new('Col','FLOAT_COLOR','POINT');C=np.broadcast_to(np.asarray(C,float),(len(V),3));c.data.foreach_set('color',np.concatenate([C,np.ones((len(V),1))],1).astype(np.float32).ravel())
    g=me.attributes.new('gl','FLOAT','POINT');g.data.foreach_set('value',np.broadcast_to(np.float32(0 if gl is None else gl),(len(V),)).astype(np.float32).ravel())
    if smooth:
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        if N is not None:me.normals_split_custom_set_from_vertices(np.stack([N[:,0],-N[:,2],N[:,1]],1).tolist())
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(M or mat());return o
def light(kind,loc,e,size=1,col=(1,1,1),to=(0,1,0)):
    d=bpy.data.lights.new('l',kind);d.energy=e;d.color=col
    if kind=='AREA':d.size=size
    if kind=='SUN':d.angle=size
    o=bpy.data.objects.new('l',d);bpy.context.collection.objects.link(o);p=Vector((loc[0],-loc[2],loc[1]));o.location=p;t=Vector((to[0],-to[2],to[1]));o.rotation_euler=(t-p).to_track_quat('-Z','Y').to_euler();return o
def cam(pos,to,fov=28,dof=None):
    d=bpy.data.cameras.new('c');d.sensor_fit='VERTICAL';d.angle_y=math.radians(fov);o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);p=Vector((pos[0],-pos[2],pos[1]));t=Vector((to[0],-to[2],to[1]));o.location=p;o.rotation_euler=(t-p).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if dof:d.dof.use_dof=True;d.dof.focus_distance=dof[0];d.dof.aperture_fstop=dof[1]
    return o
def world(top='#bfe3ff',bot='#ffe9cf',e=.75):
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;b=n['Background'];b.inputs[1].default_value=e
    t=n.new('ShaderNodeTexCoord');q=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(t.outputs['Generated'],q.inputs[0]);l.new(q.outputs[2],r.inputs[0]);r.color_ramp.elements[0].color=(*srgb(bot),1);r.color_ramp.elements[1].color=(*srgb(top),1);l.new(r.outputs[0],b.inputs[0])
HIZ=0
def render(path,w=600,h=600,spp=48,alpha=False,look='Medium High Contrast',exp=0):
    if HIZ:
        for m in bpy.data.materials:
            n=m.node_tree.nodes.get('Principled BSDF')
            if n:n.inputs['Subsurface Weight'].default_value=0;n.inputs['Sheen Weight'].default_value=0
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.max_bounces=3 if HIZ else 6;c.device='CPU'
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.render.film_transparent=alpha;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if alpha else 'RGB'
    s.view_settings.view_transform='Khronos PBR Neutral' if look=='N' else 'AgX' if look else 'Standard'
    if look and look!='N':
        try:s.view_settings.look='AgX - '+look
        except Exception as e:print(e)
    s.view_settings.exposure=exp;s.render.filepath=path;bpy.ops.render.render(write_still=True)
def studio(floor='#f3ead9'):
    world();light('SUN',(3,6,4),3.2,.12,(1,.95,.86));light('AREA',(-4,3,3),60,4,(.8,.88,1));light('AREA',(1,4,-5),160,2,(1,.93,.85))
    g=np.array([[-20,0,-20],[20,0,-20],[20,0,20],[-20,0,20]],float);obj(g,None,[[0,3,2],[0,2,1]],srgb(floor),smooth=False,M=mat('zemin',.9,0,sheen=0))
