"""Small z-buffer renderer: orthographic, flat shaded, with crease/silhouette lines. render(items, views, out)."""
import sys, numpy as np, trimesh
from PIL import Image, ImageDraw, ImageFont
def _basis(elev, azim):
    e,a=np.radians(elev),np.radians(azim)
    cam=np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)])
    right=np.cross([0,0,1.],cam); n=np.linalg.norm(right)
    right=right/n if n>1e-6 else np.array([-np.sin(a),np.cos(a),0.])
    up=np.cross(cam,right); return right,up,cam
def view(items, elev, azim, px=700, bg=(245,245,245), bounds=None, crease=28.0):
    right,up,cam=_basis(elev,azim)
    allv=np.vstack([m.vertices for m,_ in items]) if bounds is None else np.array([[x,y,z] for x in bounds[:,0] for y in bounds[:,1] for z in bounds[:,2]])
    U=allv@right; W=allv@up
    cu,cw=(U.min()+U.max())/2,(W.min()+W.max())/2; span=max(np.ptp(U),np.ptp(W))*1.06; s=px/span
    zb=np.full((px,px),-1e9); img=np.zeros((px,px,3))+np.array(bg)/255.
    L=cam*0.6+right*-0.45+up*0.65; L/=np.linalg.norm(L)
    lines=[]
    for m,col in items:
        V=m.vertices; P=np.c_[(V@right-cu)*s+px/2, px/2-(V@up-cw)*s, V@cam]
        fn=m.face_normals; front=fn@cam>1e-4
        sh=0.38+0.62*np.clip(fn@L,0,1)
        F=m.faces
        for fi in np.nonzero(front)[0]:
            p=P[F[fi]]; x0,x1=int(np.floor(p[:,0].min())),int(np.ceil(p[:,0].max())); y0,y1=int(np.floor(p[:,1].min())),int(np.ceil(p[:,1].max()))
            x0=max(x0,0); y0=max(y0,0); x1=min(x1,px-1); y1=min(y1,px-1)
            if x1<x0 or y1<y0: continue
            xs,ys=np.meshgrid(np.arange(x0,x1+1)+0.5,np.arange(y0,y1+1)+0.5)
            (ax,ay,az),(bx,by,bz),(cx,cy,cz)=p
            den=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
            if abs(den)<1e-9: continue
            l1=((by-cy)*(xs-cx)+(cx-bx)*(ys-cy))/den; l2=((cy-ay)*(xs-cx)+(ax-cx)*(ys-cy))/den; l3=1-l1-l2
            ins=(l1>=-1e-4)&(l2>=-1e-4)&(l3>=-1e-4)
            if not ins.any(): continue
            d=l1*az+l2*bz+l3*cz
            sub=zb[y0:y1+1,x0:x1+1]; upd=ins&(d>sub)
            sub[upd]=d[upd]; img[y0:y1+1,x0:x1+1][upd]=np.clip(np.array(col)*sh[fi],0,1)
        # crease + silhouette edges
        adj=m.face_adjacency; ae=m.face_adjacency_edges
        ang=m.face_adjacency_angles
        f0,f1=front[adj[:,0]],front[adj[:,1]]
        keep=((np.degrees(ang)>crease)&(f0|f1))|(f0^f1)
        for (a,b) in ae[keep]: lines.append((P[a],P[b]))
    for a,b in lines:
        n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))*1.5)+2
        t=np.linspace(0,1,n); x=(a[0]+(b[0]-a[0])*t).astype(int); y=(a[1]+(b[1]-a[1])*t).astype(int); d=a[2]+(b[2]-a[2])*t
        ok=(x>=0)&(x<px)&(y>=0)&(y<px); x,y,d=x[ok],y[ok],d[ok]
        vis=d>=zb[y,x]-0.35
        img[y[vis],x[vis]]=img[y[vis],x[vis]]*0.25
    return (img*255).astype(np.uint8)
def render(items, views, out, cols=3, px=700, titles=None, bounds=None):
    rows=int(np.ceil(len(views)/cols)); sheet=Image.new('RGB',(cols*px,rows*px),(245,245,245)); dr=ImageDraw.Draw(sheet)
    for i,(e,a) in enumerate(views):
        im=Image.fromarray(view(items,e,a,px,bounds=bounds)); sheet.paste(im,((i%cols)*px,(i//cols)*px))
        if titles: dr.text(((i%cols)*px+10,(i//cols)*px+8),titles[i],fill=(20,20,20))
    sheet.save(out)
YEL = (1.0, 181/255, 27/255)  # Inland Yellow PETG, SolidCraft estimate #FFB51B
GREEN=(0.48,0.76,0.26); BLACK=(0.22,0.22,0.24); GREY=(0.72,0.72,0.74); ORANGE=(0.95,0.45,0.1); PCB=(0.1,0.45,0.2)
if __name__=='__main__':
    out=sys.argv[1]; cols_=[GREEN,BLACK,GREY,YEL]
    ms=[(trimesh.load(f),cols_[i%4]) for i,f in enumerate(sys.argv[2:])]
    render(ms,[(28,-60),(28,30),(28,120),(28,210),(-35,-60),(-35,120)],out,cols=3)
