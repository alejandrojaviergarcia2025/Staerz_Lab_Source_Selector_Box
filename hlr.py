import cadquery as cq
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopoDS import TopoDS
VIEWS={ 'top':((0,0,1),(1,0,0)), 'front':((0,-1,0),(1,0,0)), 'right':((1,0,0),(0,1,0)),
        'left':((-1,0,0),(0,-1,0)), 'back':((0,1,0),(-1,0,0)), 'bottom':((0,0,-1),(1,0,0)),
        'iso':((1,-1,0.8),(1,1,0))}
def _edges(shape,defl=0.05):
    out=[]
    if shape is None or shape.IsNull(): return out
    ex=TopExp_Explorer(shape,TopAbs_EDGE)
    while ex.More():
        e=TopoDS.Edge_s(ex.Current()); c=BRepAdaptor_Curve(e)
        d=GCPnts_QuasiUniformDeflection(c,defl)
        if d.IsDone() and d.NbPoints()>1:
            out.append([(d.Value(i).X(),d.Value(i).Y()) for i in range(1,d.NbPoints()+1)])
        ex.Next()
    return out
def project(wp, view):
    shp=wp.val().wrapped if hasattr(wp,'val') else wp.wrapped
    n,x=VIEWS[view] if isinstance(view,str) else view
    import math
    if view=='iso':
        # make x dir perpendicular to n
        nx=gp_Dir(*n); ax=gp_Ax2(gp_Pnt(0,0,0),nx,gp_Dir(*_perp(n)))
    else:
        ax=gp_Ax2(gp_Pnt(0,0,0),gp_Dir(*n),gp_Dir(*x))
    algo=HLRBRep_Algo(); algo.Add(shp); algo.Projector(HLRAlgo_Projector(ax)); algo.Update(); algo.Hide()
    h=HLRBRep_HLRToShape(algo)
    vis=_edges(h.VCompound())+_edges(h.OutLineVCompound())
    hid=_edges(h.HCompound())+_edges(h.OutLineHCompound())
    return vis,hid
def _perp(n):
    import numpy as np
    n=np.array(n,float); n/=np.linalg.norm(n); z=np.array([0,0,1.0])
    x=np.cross(z,n); x/=np.linalg.norm(x); return tuple(x)
