from __future__ import annotations
import argparse,csv,json,math,random
from pathlib import Path

class AB:
    def __init__(self): self.x=320.0; self.v=0.0; self.initialized=False
    def step(self,z,dt):
        if not self.initialized: self.x=z; self.initialized=True; return self.x
        pred=self.x+self.v*dt; r=z-pred; self.x=pred+.65*r; self.v+=.18*r/dt; return self.x

def simulate(frames=300,seed=6,dt=.033):
    rng=random.Random(seed); fx=AB(); fy=AB(); gx=gy=0.0; rows=[]
    for k in range(frames):
        tx=320+120*math.sin(k/42); ty=240+75*math.cos(k/55); visible=rng.random()>.08
        if visible:
            mx=tx+rng.gauss(0,2.5); my=ty+rng.gauss(0,2.5); ex=fx.step(mx,dt); ey=fy.step(my,dt)
        else: ex=fx.x+fx.v*dt; ey=fy.x+fy.v*dt; fx.x=ex; fy.x=ey
        gx=max(-30,min(30,gx+.015*(ex-320))); gy=max(-20,min(20,gy+.015*(ey-240)))
        rows.append({"frame":k,"truth_x":tx,"truth_y":ty,"estimate_x":ex,"estimate_y":ey,"visible":int(visible),"pixel_error":math.hypot(ex-tx,ey-ty),"gimbal_x_deg":gx,"gimbal_y_deg":gy})
    return rows

def metrics(rows):
    return {"frames":len(rows),"availability":round(sum(r["visible"] for r in rows)/len(rows),4),"pixel_rmse":round(math.sqrt(sum(r["pixel_error"]**2 for r in rows)/len(rows)),3),"max_abs_gimbal_deg":round(max(max(abs(r["gimbal_x_deg"]),abs(r["gimbal_y_deg"])) for r in rows),3)}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--frames",type=int,default=300); p.add_argument("--output",type=Path,default=Path("artifacts")); a=p.parse_args(); rows=simulate(a.frames); a.output.mkdir(parents=True,exist_ok=True)
    with (a.output/"image_plane.csv").open("w",newline="",encoding="utf-8") as f: w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    report=metrics(rows); (a.output/"summary.json").write_text(json.dumps(report,indent=2)); print(json.dumps(report,indent=2))
if __name__=="__main__": main()
