"""The bed and everything that moves with it, as one model for every check (issue #30).

Until 2026-12-26 each check had its own boxes for the carriage, its screws and the bed, and all of them took the bed's
most forward position from a mistake: the carriage block was stopped at the Y idler's rear face (Y 80), which is where the
idler's bounding box starts. The idler is only that tall from Y 100 on, and the block runs over its low part. The bed goes
14.8 mm further forward than those boxes had it.

Frame: the case frame of docs/frame-geometry.md. X from the bed extrusion's side face on the front-case side, Y from the
cross piece's front face toward the front, Z up from the extrusions' underside. Every part is given "as drawn", where
Squirrelbrain's machine model has it, and moved along Y by a shift.

Where the numbers come from: his STEP, read with tools/stepbox.py. `travel_from_step.py occ.pkl` reads them again and compares
them with this file. Round parts are written as cylinders on their measured axes with their nominal sizes, because a STEP
gives only two points for a circle.

How a firmware Y becomes a shift:
  - The carriage block is 58.8 mm long on a 250 mm rail: 191.2 mm of travel. kevin's Y range is -6 to 185: 191 mm. So the
    range is the rail: at Y -6 the block's rear end is at the rail's rear end, where the Y endstop is in his model.
  - That puts the nozzle (Y -29.9 in his model) 2.3 mm inside the bed plate's front edge at Y 0. The plate is 184 mm and the
    printed area 180, so 2.0 would be exact: the two agree to 0.3 mm.
  - Neither was measured on kevin. A Y endstop a millimetre off moves everything here by a millimetre.
Forward of Y 185 his model has 1 mm before the belt tensioner's body meets the idler (travel_from_step.py), so the firmware's
limit is the mechanical one. OVER is how far past each limit the checks also look."""
import numpy as np
from manifold3d import Manifold
Y_MIN,Y_MAX=-6.0,185.0                      # kevin's [stepper_y] position_min and position_max
RAIL=(-155.0,95.0)                          # MGN15 rail, 250 mm, on top of the bed extrusion
BLOCK=(-30.5,-36.4,64.0,1.5,22.4,76.0)      # MGN15H carriage body as drawn
NOZZLE_Y=-29.9                              # the hotend's axis in his model
HOME=RAIL[0]-BLOCK[1]                       # shift at Y_MIN: -118.6
def shift(y): return HOME+(y-Y_MIN)         # firmware Y -> shift from the model's position
FWD=shift(Y_MAX)                            # +72.4
OVER=2.0
BED=(-106.5,-99.0,92.8,77.5,85.0,98.2)      # bed plate with its sheet, as drawn; its front edge is at Y 85 + shift
PRINT=(-104.5,-97.0,98.2,75.5,83.0,278.2)   # the 180 x 180 printed area, 180 tall: anything printed
M4=((22.97,-7.04),(-52.03,30.46),(-52.03,-44.54))   # the bed's three mounting screws; the sub plate is round them, 5 mm radius
PLATE_Z=(75.95,79.95)                       # sub plate (the carriage plate)
M3_UNDER=((11.75,-12.65),(11.75,-1.45))     # two M3 with their heads under the plate
def box(x0,y0,z0,x1,y1,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cz(x,y,z0,z1,r,n=48): return Manifold.cylinder(z1-z0,r,r,n).translate([x,y,z0])
def cy(x,z,y0,y1,r): return Manifold.cylinder(y1-y0,r,r,48).rotate([-90,0,0]).translate([x,y0,z])
def cx(y,z,x0,x1,r): return Manifold.cylinder(x1-x0,r,r,48).rotate([0,90,0]).translate([x0,y,z])
def parts():
    """Every moving part as drawn: (name, group, solid). Each solid is convex, so a sweep is the hull of its two ends."""
    p=[('bed plate','bed',box(*BED)),('print space (180 mm tall)','print',box(*PRINT)),
       ('carriage plate','carriage',Manifold.batch_hull([cz(x,y,*PLATE_Z,5.0) for x,y in M4])),
       ('carriage block','carriage',box(*BLOCK))]
    for x,y in M4:
        w='(%.0f, %.0f)'%(x,y)
        p+=[('bed screw M4 x 30 '+w,'carriage',cz(x,y,67.8,92.8,2.0)),('its nut '+w,'carriage',cz(x,y,70.2,75.2,7.0/np.sqrt(3),6)),
            ('its washer under the plate '+w,'carriage',cz(x,y,75.2,PLATE_Z[0],4.0)),('its spacer '+w,'carriage',cz(x,y,PLATE_Z[1],92.8,4.0))]
    for x,y in M3_UNDER: p.append(('M3 head under the plate (%.0f, %.0f)'%(x,y),'carriage',cz(x,y,72.1,PLATE_Z[0],2.75)))
    p+=[('belt mount','belt',box(-58.5,-34.5,54.0,-30.5,19.5,76.0)),('belt tensioner','belt',box(-55.4,-0.5,58.1,-34.7,24.5,67.8)),
        ('tensioner screw M5 x 50','belt',cy(-50.5,62.95,-25.5,29.5,4.25)),
        ('belt clamp screw M3 x 25, front','belt',cx(3.45,71.95,-61.5,-33.5,2.75)),('belt clamp screw M3 x 25, rear','belt',cx(-12.85,71.95,-61.5,-33.5,2.75))]
    return p
def at(s,groups=None): return [(n,g,m.translate([0,float(s),0])) for n,g,m in parts() if groups is None or g in groups]
def swept(s0=HOME,s1=FWD,groups=None):
    """Each part swept from shift s0 to s1."""
    return [(n,g,Manifold.batch_hull([m.translate([0,float(s0),0]),m.translate([0,float(s1),0])])) for n,g,m in parts() if groups is None or g in groups]
def union(items):
    u=Manifold()
    for _,_,m in items: u=u+m
    return u
def nearest(fixed,items,reach=60.0):
    """(gap, name, shared volume) of the moving part nearest a fixed solid. gap is 0 if they share anything."""
    best=None
    for n,_,m in items:
        v=(m^fixed).volume(); g=0.0 if v>1e-6 else m.min_gap(fixed,reach)
        if best is None or (g,-v)<(best[0],-best[2]): best=(g,n,v)
    return best
if __name__=='__main__':
    print('firmware Y %.0f..%.0f is shift %+.1f..%+.1f from the model\'s position'%(Y_MIN,Y_MAX,HOME,FWD))
    print('at Y %.0f: bed plate front edge at Y %.1f, carriage plate front at %.1f, block %.1f..%.1f'%(Y_MAX,BED[4]+FWD,M4[1][1]+5+FWD,BLOCK[1]+FWD,BLOCK[4]+FWD))
    print('at Y %.0f: bed plate front edge at Y %.1f, rear edge at %.1f, block %.1f..%.1f'%(Y_MIN,BED[4]+HOME,BED[1]+HOME,BLOCK[1]+HOME,BLOCK[4]+HOME))
    print('nozzle at Y %.1f: at firmware Y 0 it is %.1f mm inside the bed plate\'s front edge'%(NOZZLE_Y,BED[4]+shift(0)-NOZZLE_Y))
    for n,g,m in parts():
        b=np.asarray(m.to_mesh().vert_properties)[:,:3]; print('  %-9s %-34s X %7.2f..%7.2f  Y %7.2f..%7.2f  Z %6.2f..%6.2f'%(g,n,b[:,0].min(),b[:,0].max(),b[:,1].min(),b[:,1].max(),b[:,2].min(),b[:,2].max()))
