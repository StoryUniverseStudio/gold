"""Rebuilds Gold.blend.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py
"""
import bpy, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE))
def make(name,T=None):   # short names for adding nodes, in a new material or in a node group
    m=None
    if T is None: m=bpy.data.materials.new(name); T=m.node_tree
    N=T.nodes; L=T.links.new; b=N.get('Principled BSDF'); x=[0]
    class K: pass
    k=K(); k.m,k.b,k.L,k.N=m,b,L,N
    def n(t,**kw):
        q=N.new(('' if t.startswith('NodeGroup') else 'ShaderNode')+t); x[0]+=1; q.location=(-2400+(x[0]%8)*240,500-(x[0]//8)*330)
        for a,v in kw.items(): setattr(q,a,v)
        return q
    def put(v,s):
        if isinstance(v,(int,float)): s.default_value=v
        elif isinstance(v,tuple): s.default_value=(*v,1) if len(s.default_value)==4 else v
        else: L(v,s)
    def math(op,*a,clamp=False):
        q=n('Math',operation=op,use_clamp=clamp); [put(v,q.inputs[i]) for i,v in enumerate(a)]; return q.outputs[0]
    def rng(v,a,c,d,e): q=n('MapRange'); [put(w,q.inputs[i]) for i,w in enumerate((v,a,c,d,e))]; return q.outputs[0]
    def mix(f,a,c,mode='MIX'): q=n('Mix',data_type='RGBA',blend_type=mode); put(f,q.inputs[0]); put(a,q.inputs[6]); put(c,q.inputs[7]); return q.outputs[2]
    def att(a): q=n('Attribute',attribute_name=a); return q.outputs[2]
    def noise(v,sc,det=4,r=.6): q=n('TexNoise'); put(v,q.inputs['Vector']); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=r; return q.outputs[0]
    def mp(v,rot,sc): q=n('Mapping'); put(v,q.inputs[0]); q.inputs[2].default_value=(0,0,rot); q.inputs[3].default_value=sc; return q.outputs[0]
    def hsv(c,s,v): q=n('HueSaturation'); q.inputs['Saturation'].default_value=s; q.inputs['Value'].default_value=v; put(c,q.inputs['Color']); return q.outputs[0]
    def bump(h,dist,st=1.,nrm=None):
        q=n('Bump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=dist; put(h,q.inputs['Height'])
        if nrm is not None: L(nrm,q.inputs['Normal'])
        return q.outputs[0]
    k.n,k.put,k.math,k.rng,k.mix,k.att,k.noise,k.mp,k.hsv,k.bump=n,put,math,rng,mix,att,noise,mp,hsv,bump
    k.ob=n('TexCoord').outputs['Object']; k.uv=n('UVMap',uv_map='UVMap').outputs[0]; return k


def tools(k):   # short names for the sums
    M=k.math; mul=lambda a,*r:mul(M('MULTIPLY',a,r[0]),*r[1:]) if r else a; add=lambda a,*r:add(M('ADD',a,r[0]),*r[1:]) if r else a; return M,mul,add,(lambda *a:M('SUBTRACT',*a))


def metal(name,bright,warm,dirt,tarnish,rough,film):
    """A soft precious metal that has been handled for years. Reads wear, cavity and grime."""
    k=make(name); M,mul,add,sub=tools(k); p=k.ob; big=k.noise(p,55,5,.6); mid=k.noise(p,420,4,.6); fine=k.noise(p,5200,3,.65)
    lines=[k.rng(k.noise(k.mp(k.mp(p,r,(1,1,1)),0,(s,s*w,s*w)),1,2,.5),lo,lo+.08,0.,1.) for r,s,w,lo in ((.35,6500,.07,.71),(1.35,5200,.06,.72),(2.25,7600,.08,.71),(2.95,5800,.06,.73),(.85,3600,.040,.74),(1.90,4400,.05,.73))]; hair=lines[0]
    for l in lines[1:]: hair=M('MAXIMUM',hair,l)
    wear,cav,gr=k.att('wear'),k.att('cavity'),k.att('grime'); blot=k.rng(big,.35,.70,0.,1.)
    dull=mul(add(mul(blot,.60),mul(k.rng(mid,.35,.7,0.,1.),.30),.12),film,sub(1.,mul(wear,.9))); c=k.mix(k.rng(mid,.3,.7,0.,.5),bright,warm); c=k.mix(dull,c,tarnish); dark=k.rng(add(mul(cav,.95),mul(gr,.45),mul(sub(mid,.5),.45)),.22,.70,0.,1.); c=k.mix(mul(dark,.95),c,dirt); k.put(c,k.b.inputs['Base Color'])
    k.put(sub(1.,mul(dark,.80)),k.b.inputs['Metallic']); k.put(add(rough,mul(dull,.20),mul(dark,.35),mul(wear,-.09),mul(sub(mid,.5),.22),mul(hair,.04)),k.b.inputs['Roughness']); grain=k.noise(p,1700,4,.65); k.b.inputs['Specular IOR Level'].default_value=.25; k.put(k.bump(add(mul(hair,-.38),mul(fine,.35),mul(grain,1.2),mul(mid,2.2)),.000014,1.),k.b.inputs['Normal']); k.m.diffuse_color=(*bright,1)


NAME = 'Gold'
bpy.ops.wm.read_factory_settings(use_empty=True); metal('Handled gold',(1.,.675,.265),(1.,.62,.205),(.13,.048,.014),(.93,.50,.145),.27,.34); metal('Bright gold',(1.,.715,.315),(1.,.67,.26),(.26,.12,.038),(.96,.58,.20),.19,.16)


def save(name):
    for m in bpy.data.materials: m.asset_mark(); m.use_fake_user = True
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


save(NAME); print('MADE', NAME, [m.name for m in bpy.data.materials])
