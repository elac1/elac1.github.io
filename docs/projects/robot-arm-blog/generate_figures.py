"""Original editorial diagrams. SVG is the editable source; WebP is rendered with Sharp."""
from pathlib import Path
from math import cos, sin, sqrt, atan2, pi, hypot
from heapq import heappush, heappop
from html import escape
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'src/content/posts/robot-arm-ik-moveit/images'
OUT.mkdir(parents=True, exist_ok=True)
BG, INK, MUTED, BORDER = '#f7f8f5', '#193344', '#617381', '#dde5e7'
TEAL, ORANGE, RED, BLUE = '#087f8c', '#dc772d', '#c64d56', '#526cd4'

class Figure:
    def __init__(self, n, title, subtitle, height=650):
        self.h, self.parts = height, []
        self.parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc><defs>')
        for name, color in [('teal',TEAL),('ink',INK),('red',RED),('muted',MUTED),('blue',BLUE),('orange',ORANGE)]:
            self.parts.append(f'<marker id="{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{color}"/></marker>')
        self.parts.append('</defs><g font-family="Noto Sans CJK SC, sans-serif">')
        self.rect(0,0,1200,height,BG,0)
        self.text(44,44,f'ROBOT ARM NOTES   /   {n:02d}',17,TEAL,600)
        self.text(44,99,title,37,INK,700)
        self.text(44,141,subtitle,22,MUTED)
        self.line(44,height-53,1156,height-53,BORDER,1)
        self.text(44,height-22,'从 IK 到 MoveIt  ·  原创教学示意',17,MUTED)
    def text(self,x,y,t,size=24,color=INK,weight=400,anchor='start'):
        self.parts.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(t)}</text>')
    def rect(self,x,y,w,h,fill='white',r=18,stroke=None):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="1.5"' if stroke else '')+'/>')
    def line(self,x1,y1,x2,y2,color=INK,width=3,arrow=None,dash=None,opacity=1):
        self.parts.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" opacity="{opacity}"'+(f' marker-end="url(#{arrow})"' if arrow else '')+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def path(self,d,color=INK,width=3,fill='none',arrow=None,dash=None,opacity=1):
        self.parts.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"'+(f' marker-end="url(#{arrow})"' if arrow else '')+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def circle(self,x,y,r,fill='white',stroke=INK,width=3,opacity=1):
        self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" opacity="{opacity}"/>')
    def cup(self,x,y,s=1):
        self.parts.append(f'<g transform="translate({x},{y}) scale({s})">')
        self.path('M -27 -37 L -22 31 Q 0 40 22 31 L 27 -37 Z',ORANGE,3,'#fff0dd')
        self.path('M 27 -25 C 65 -30 63 23 25 17',ORANGE,4)
        self.path('M -25 -36 Q 0 -47 25 -36 Q 0 -24 -25 -36',ORANGE,3,'#fff8ed')
        self.parts.append('</g>')
    def gripper(self,x,y,a=0,color=TEAL,s=1):
        self.parts.append(f'<g transform="translate({x},{y}) rotate({a}) scale({s})">')
        self.line(-90,0,-39,0,color,13)
        self.line(-39,-36,-39,36,color,9)
        self.path('M -39 -36 L 12 -36 L 12 -23',color,7)
        self.path('M -39 36 L 12 36 L 12 23',color,7)
        self.circle(0,0,4,color,color,1)
        self.parts.append('</g>')
    def arm(self,points,color=TEAL,width=16,opacity=1):
        for a,b in zip(points,points[1:]): self.line(*a,*b,color,width,opacity=opacity)
        for x,y in points: self.circle(x,y,10,'white',color,4,opacity)
    def save(self,name):
        self.parts.append('</g></svg>')
        OUT.joinpath(name+'.svg').write_text(''.join(self.parts))

f=Figure(1,'知道位置，还要确定朝向','同一个杯子，选定不同的抓取方式，末端的目标位姿也会不同。')
for x,title,angle in [(44,'从上方接近',90),(618,'从侧面接近',0)]:
    f.rect(x,180,538,341,'white',18,BORDER)
    f.text(x+25,220,title,25,INK,600)
    f.line(x+55,452,x+485,452,BORDER,5)
    f.cup(x+285,408,1.15)
    f.gripper(x+285,391,angle,s=1.15)
    if angle==90: f.line(x+285,265,x+285,298,ORANGE,4,'orange')
    else: f.line(x+94,391,x+150,391,ORANGE,4,'orange')
    f.line(x+64,414,x+118,414,RED,3,'red')
    f.line(x+64,414,x+64,359,TEAL,3,'teal')
    f.text(x+123,421,'x',18,RED)
    f.text(x+55,348,'z',18,TEAL)
    f.text(x+38,489,'base_link 参考系',20,MUTED)
    f.line(x+333,388,x+422,325,MUTED,2,dash='4 5')
    f.text(x+355,305,'目标工具位姿',20,TEAL,600)
f.text(600,565,'位置回答“到哪里”，姿态回答“朝哪里”。',26,INK,600,'middle')
f.save('01-position-and-pose')

f=Figure(2,'同一个末端位姿，可以对应不同的关节解','FK：由关节配置求位姿。IK：由目标位姿寻找关节配置。',700)
b=(82,270); w=(350,100); L1,L2=205,172
d=hypot(w[0]-b[0],w[1]-b[1]); a=(L1*L1-L2*L2+d*d)/(2*d); h=sqrt(L1*L1-a*a)
u=((w[0]-b[0])/d,(w[1]-b[1])/d)
solutions=[]
for side in [-1,1]: solutions.append((b[0]+a*u[0]-side*h*u[1],b[1]+a*u[1]+side*h*u[0]))
for x,label,e,color in [(44,'解 A：肘部上抬',solutions[0],TEAL),(618,'解 B：肘部下放',solutions[1],BLUE)]:
    f.rect(x,183,538,385,'white',18,BORDER)
    f.text(x+25,225,label,25,color,600)
    points=[(x+b[0],190+b[1]),(x+e[0],190+e[1]),(x+w[0],190+w[1]),(x+410,190+w[1])]
    f.line(x+40,489,x+140,489,INK,8)
    f.line(x+82,460,x+82,484,INK,15)
    f.arm(points,color)
    f.gripper(x+450,190+w[1],0,color,.60)
    f.line(x+450,190+w[1],x+493,190+w[1],ORANGE,3,'orange')
    f.text(x+372,263,'相同的工具朝向',20,MUTED,anchor='middle')
    f.text(x+25,543,'三段连杆长度一致，腕部角度随肘部变化',20,MUTED)
f.rect(190,587,820,43,'#e5f1ee',12)
f.text(600,616,'q 不同，FK(q) 仍可能得到相同的末端位姿。',25,TEAL,600,'middle')
f.save('02-fk-and-ik')

# A genuine discrete collision example: 2R links against a circle.
L1,L2=165.,140.
ob=(130.,190.); radius=27.; margin=9.
def fk(q):
    a,b=[v*pi/180 for v in q]
    e=(L1*cos(a),L1*sin(a)); tip=(e[0]+L2*cos(a+b),e[1]+L2*sin(a+b))
    return [(0.,0.),e,tip]
def point_segment(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    t=max(0.,min(1.,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)))
    return hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def valid(q):
    pts=fk(q)
    return all(point_segment(ob,a,b)>radius+margin for a,b in zip(pts,pts[1:]))
def edge(a,b):
    return all(valid(tuple(a[j]+(b[j]-a[j])*i/12 for j in (0,1))) for i in range(13))
start,goal=(5,120),(100,-70)
assert valid(start) and valid(goal)
mid=tuple((a+b)/2 for a,b in zip(start,goal))
assert not valid(mid)
heap=[(0,0,start)]; cost={start:0}; prev={}
while heap:
    _,g,q=heappop(heap)
    if q==goal: break
    if g!=cost[q]: continue
    for da,db in [(5,0),(-5,0),(0,5),(0,-5),(5,5),(5,-5),(-5,5),(-5,-5)]:
        nxt=(q[0]+da,q[1]+db)
        if not (-20<=nxt[0]<=155 and -145<=nxt[1]<=145): continue
        if not edge(q,nxt): continue
        ng=g+hypot(da,db)
        if ng<cost.get(nxt,1e9):
            cost[nxt]=ng; prev[nxt]=q
            heappush(heap,(ng+hypot(nxt[0]-goal[0],nxt[1]-goal[1]),ng,nxt))
assert goal in cost
route=[goal]
while route[-1]!=start: route.append(prev[route[-1]])
route=route[::-1]
# Greedily simplify only edges that pass a denser collision check.
simple=[route[0]]; i=0
while i<len(route)-1:
    j=len(route)-1
    while not edge(route[i],route[j]): j-=1
    simple.append(route[j]); i=j
f=Figure(3,'起点、终点都没撞，中途也可能撞','需要检查沿途的整条机械臂，而不只是夹爪到达的那个点。',670)
for x,title,color in [(44,'起点与终点',INK),(425,'直接插值：中途碰撞',RED),(806,'绕行：寻找可行连接',TEAL)]:
    f.rect(x,183,350,363,'white',18,BORDER)
    f.text(x+20,224,title,23,color,600)
    base=(x+90,503); scale=.68
    transform=lambda q:[(base[0]+a*scale,base[1]-b*scale) for a,b in fk(q)]
    ox,oy=base[0]+ob[0]*scale,base[1]-ob[1]*scale
    f.circle(ox,oy,radius*scale,'#fde6e7',RED,2)
    f.text(x+272,386,'障碍物',19,RED,anchor='middle')
    f.line(x+227,391,ox+17,oy+3,RED,1.5)
    f.line(base[0]-25,base[1]+14,base[0]+25,base[1]+14,INK,7)
    if x==44:
        f.arm(transform(start),TEAL,10)
        f.arm(transform(goal),BLUE,10)
        f.text(x+20,273,'青：起点  /  蓝：终点',19,MUTED)
    elif x==425:
        for q in (start,goal): f.arm(transform(q),MUTED,7,.20)
        f.arm(transform(mid),RED,12)
        f.line(ox-11,oy-11,ox+11,oy+11,RED,4)
        f.line(ox-11,oy+11,ox+11,oy-11,RED,4)
        f.text(x+20,273,'目标能到达 ≠ 沿途可通行',19,MUTED)
    else:
        # All ghost configurations are actual samples on the verified 2D route.
        samples=[]
        for a,b in zip(simple,simple[1:]):
            samples.extend(tuple(a[j]+(b[j]-a[j])*t/4 for j in (0,1)) for t in range(4))
        for q in samples[::max(1,len(samples)//3)]: f.arm(transform(q),TEAL,7,.18)
        f.arm(transform(goal),TEAL,11)
        f.text(x+20,273,'每条连杆都要参与检查',19,MUTED)
f.text(600,590,'示例：平面两关节模型 + 圆形障碍物 + 离散搜索',23,INK,600,'middle')
f.save('03-collision-and-planning')
OUT.joinpath('geometry-check.json').write_text(json.dumps({'ik':{'link_lengths':[205,172,60],'elbows':solutions,'wrist':[350,100],'base':[82,270]},'collision':{'start':start,'goal':goal,'direct_midpoint_collides':True,'simplified_route':simple,'edge_samples':13,'circle_radius':radius,'link_clearance':margin},'note':'Educational 2D geometry only; no hardware or MoveIt execution.'},indent=2))

f=Figure(4,'路径回答“经过哪里”，轨迹再安排“什么时候”','相同的关节配置序列，加入时间后，才能描述运动的快慢。',610)
f.rect(44,182,538,273,'white',18,BORDER); f.rect(618,182,538,273,'white',18,BORDER)
f.text(70,226,'PATH  /  几何路径',25,INK,600)
f.text(644,226,'TRAJECTORY  /  带时间的轨迹',25,TEAL,600)
for origin,timed in [(44,False),(618,True)]:
    f.line(origin+72,330,origin+465,330,BORDER,5)
    for i,t in enumerate(['0.0 s','0.8 s','1.9 s','3.0 s']):
        x=origin+75+i*127
        f.circle(x,330,14,TEAL if timed else 'white',TEAL if timed else INK,3)
        f.text(x,294,f'q{i}',24,INK,600,'middle')
        f.text(x,379,t if timed else '时间未定',20,TEAL if timed else MUTED,anchor='middle')
f.text(600,495,'速度、加速度限制 → 时间参数化 → 控制器执行',26,INK,600,'middle')
f.save('04-path-and-trajectory')

f=Figure(5,'MoveIt 把求解、规划与执行接口连接起来','IK 是其中的一类问题；MoveIt 是组织这些能力的框架。',885)
f.rect(352,179,496,83,INK,15)
f.text(600,212,'应用程序',24,'white',600,'middle'); f.text(600,243,'目标位姿 / 关节目标',21,'#d3e4e9',anchor='middle')
f.line(600,266,600,311,INK,3,'ink')
f.rect(44,318,1112,306,'#e9f3f0',22,'#b8d7d1')
f.text(70,355,'MoveIt  /  典型规划链路',25,TEAL,700)
for x,title,line1,line2 in [(70,'模型与场景','URDF / SRDF','当前状态 / 障碍物'),(347,'运动学求解','FK / IK','候选状态与约束'),(624,'运动规划','路径搜索','碰撞与约束检查'),(901,'轨迹处理','时间参数化','关节运动限制')]:
    f.rect(x,388,229,150,'white',14,BORDER)
    f.text(x+114.5,428,title,26,INK,600,'middle')
    f.text(x+114.5,474,line1,22,TEAL,anchor='middle')
    f.text(x+114.5,511,line2,20,MUTED,anchor='middle')
for x in (307,584,861): f.line(x,461,x+31,461,TEAL,3,'teal')
f.text(600,590,'实际规划过程中，这些能力会相互调用。',22,MUTED,anchor='middle')
f.line(600,628,600,668,INK,3,'ink')
f.rect(352,677,496,85,'white',15,BORDER)
f.text(600,714,'控制器 → 驱动 / 仿真接口 → 机械臂',24,INK,600,'middle')
f.text(600,746,'接收轨迹，执行运动',21,MUTED,anchor='middle')
f.path('M 348 718 H 195 V 633',BLUE,3,arrow='blue')
f.text(171,665,'关节状态',20,BLUE,anchor='end')
f.text(171,698,'反馈',20,BLUE,anchor='end')
f.save('05-moveit-pipeline')

f=Figure(6,'一次抓取，要把多个阶段接起来','每个阶段都有自己的目标；抓住物体后，规划场景也需要更新。',730)
labels=[('预抓取','夹爪张开，移到附近'),('接近','沿选定方向靠近'),('夹紧','执行并确认抓取'),('抬起','物体随夹爪运动'),('搬运','连同物体检查碰撞'),('放置','下降、松开、撤离')]
for i,(title,sub) in enumerate(labels):
    row,col=divmod(i,3); x=44+col*381; y=185+row*211
    f.rect(x,y,350,188,'white',18,BORDER)
    f.circle(x+31,y+32,17,TEAL,TEAL,1)
    f.text(x+31,y+39,str(i+1),20,'white',600,'middle')
    f.text(x+61,y+41,title,25,INK,600)
    cy=y+110
    f.line(x+118,y+150,x+298,y+150,BORDER,3)
    f.cup(x+247,cy+7,.60)
    if i==0:
        f.gripper(x+136,cy-16,0,s=.57)
        f.line(x+166,cy-16,x+200,cy-16,ORANGE,3,'orange')
    elif i==1:
        f.gripper(x+214,cy+7,0,s=.57)
        f.line(x+130,cy+7,x+164,cy+7,ORANGE,3,'orange')
    elif i==2: f.gripper(x+247,cy+7,0,s=.57)
    elif i in (3,4):
        # Cover the on-table reference and redraw the carried object clearly above it.
        f.rect(x+218,cy-20,75,55,'white',0)
        f.cup(x+247,cy-18,.60); f.gripper(x+247,cy-18,0,s=.57)
        if i==3: f.line(x+302,cy+9,x+302,cy-32,ORANGE,3,'orange')
        else: f.line(x+287,cy-28,x+323,cy-28,ORANGE,3,'orange')
    else:
        f.gripper(x+173,cy-22,0,s=.57)
        f.line(x+150,cy+7,x+115,cy+7,ORANGE,3,'orange')
    f.text(x+20,y+175,sub,21,MUTED)
    if col<2: f.line(x+355,y+92,x+376,y+92,TEAL,2.5,'teal')
f.path('M 1155 376 V 387 H 28 V 488 H 39',TEAL,2.5,arrow='teal')
f.text(600,648,'MTC：组织这些阶段，并寻找能衔接的任务解。',25,TEAL,600,'middle')
f.save('06-grasp-stages')
print(f'Wrote six SVG figures to {OUT}')
print('Collision example:', json.dumps(simple))
