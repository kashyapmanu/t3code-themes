"""Builds Kasumi Grid from Hanami Kasumi. Usage: python3 make_kasumi_grid.py kasumi-grid.json
Two grids in the side margins: one falls from the top right, a quieter one rises from the bottom left."""
import json,os,random,sys,urllib.parse
C=18          # square size in px
COLUMN=415    # half the width of the chat text column
# cols, rows, width at the corner, width at the tail, curve, lit squares, strength, seed
RIGHT=(21,38,19,1.5,1.5,13,1,11); LEFT=(17,25,14,1,1.6,7,.8,4)
DK=(('#f58bd0','#a794ff','#ff8f8a'),'#f2ebef26',.9,.2); LT=(('#d873ab','#9384dc','#e58a86'),'#3a263322',.95,.13)
def shape(cols,rows,w0,w1,curve,seed):
    """Squares measured from the corner: solid near it, stepped edge, then loose pieces."""
    R=random.Random(seed); on=set(); edge=[]; j=0
    for y in range(rows):
        if y%2==0 or R.random()<.35: j=R.choice([-2,-1,0,0,1,2])
        w=max(0,round(w1+(w0-w1)*(1-y/rows)**curve+j*(1-.5*y/rows)))
        for x in range(min(w,cols)):
            if x<w-3 or R.random()<.82: on.add((x,y))
        edge.append(w)
    loose=set()
    for y in range(1,rows-2,3):
        if R.random()<.75:
            x=edge[y]+R.randint(1,3)
            for q in range(R.choice([1,1,2])):
                if x+q<cols: loose.add((x+q,y))
            if R.random()<.4 and x<cols: loose.add((x,y+1))
    return on,loose-on,edge
def svg(p,look,flip,still):
    cols,rows,w0,w1,curve,n,amt,seed=p; pal,line,k,bloom=look; k*=amt; W,H=cols*C,rows*C; F="width='100%' height='100%'"
    on,loose,edge=shape(cols,rows,w0,w1,curve,seed); R=random.Random(seed+1)
    # flip=True: corner at top right; otherwise at bottom left
    at=(lambda x,y:(cols-1-x,y)) if flip else (lambda x,y:(x,rows-1-y))
    cells={at(*c) for c in on|loose}; d=''
    for y in range(rows):
        x=0
        while x<cols:
            if (x,y) in cells:
                a=x
                while (x,y) in cells: x+=1
                d+=f"M{a} {y}h{x-a}v1H{a}z"
            x+=1
    cx,cy=(1,0) if flip else (0,1); sx,sy=(-1,1) if flip else (1,-1)
    s=f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}'>"
    if not still: s+="<style>@keyframes d{to{transform:translate(var(--x),var(--y))}}@keyframes c{0%,100%{opacity:0}45%,55%{opacity:var(--o)}}.d{animation:d 18s ease-in-out infinite alternate}.c{opacity:0;animation:c 7s ease-in-out infinite}</style>"
    s+=f"<pattern id='p' width='{C}' height='{C}' patternUnits='userSpaceOnUse'><path d='M{C-.5} 0V{C-.5}H0' fill='none' stroke='#fff'/></pattern><radialGradient id='f' cx='{cx}' cy='{cy}' r='1.1'><stop stop-color='#fff'/><stop offset='1' stop-color='#fff' stop-opacity='.3'/></radialGradient>"
    for i,col in enumerate(pal[:2]): s+=f"<radialGradient id='g{i}'><stop stop-color='{col}'/><stop offset='.4' stop-color='{col}' stop-opacity='.55'/><stop offset='1' stop-color='{col}' stop-opacity='0'/></radialGradient>"
    s+=f"<mask id='f2'><rect {F} fill='url(#f)'/></mask><mask id='m'><g mask='url(#f2)' fill='#fff'><path id='s' transform='scale({C})' d='{d}'/><path transform='translate(-1 -1)scale({C})' d='D2'/></g></mask><mask id='l'><rect {F} fill='url(#p)'/></mask><g mask='url(#m)'>"
    s=s.replace("<path transform='translate(-1 -1)scale(%d)' d='D2'/>"%C,"<use href='#s' x='-1' y='-1'/>")
    X0,Y0=W*cx,H*cy; b=[(X0+sx*W*.3,Y0+sy*H*.1,sx*-W*.12,sy*H*.42,150,0),(X0+sx*W*.12,Y0+sy*H*.62,sx*W*.3,-sy*H*.45,120,-11)]
    def put(op):
        return ''.join("<circle "+("" if still else f"class='d' style='--x:{dx:.0f}px;--y:{dy:.0f}px;animation-delay:{dl-5}s' ")+f"cx='{x:.0f}' cy='{y:.0f}' r='{q}' fill='url(#g{i})' opacity='{op:.2g}'/>" for i,(x,y,dx,dy,q,dl) in enumerate(b))
    s+=f"<g mask='url(#l)'><rect {F} fill='{line}'/>{put(k)}</g>{put(k*bloom)}"
    # lit squares gather along the breaking edge, a few sit deeper
    rim=sorted(c for c in on if c[0]>=edge[c[1]]-4); deep=sorted(on-set(rim))
    pick=R.sample(rim,round(n*.65)); pick+=R.sample(deep,n-len(pick))
    for c in pick:
        x,y=at(*c); o=R.uniform(.3,.55)*k; col=R.choice([pal[0],pal[0],pal[1],pal[1],pal[2]])
        s+="<rect "+(f"opacity='{o*.7:.2f}'" if still else f"class='c' style='--o:{o:.2f};animation-duration:{R.uniform(6,11):.1f}s;animation-delay:-{R.uniform(0,11):.1f}s'")+f" x='{x*C}' y='{y*C}' width='{C-1}' height='{C-1}' fill='{col}'/>"
    # "<" must stay escaped: a raw </style> ends the page's stylesheet
    return 'url("data:image/svg+xml,'+urllib.parse.quote(s+"</g></svg>",safe=" ='/:;,.()-{}@*+>!")+'")'
d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hanami-kasumi.json'))); L=d['css'].split('\n'); sel='[data-workspace-area="conversation"]'
i=[n for n,x in enumerate(L) if x.startswith(sel+'::before')]; f=[n for n,x in enumerate(L) if x.startswith('@media(min-height:34rem){h1:has([data-draft-project-trigger])::before')]
assert len(i)==len(f)==1; i=i[0]; f=f[0]
assert L[i-2]=='@media(prefers-reduced-motion:no-preference){' and L[i+1]=='}' and L[f].count('{')==L[f].count('}')
def rules(still): return ''.join(f"{a} {sel}::before{{background:{svg(RIGHT,look,True,still)} right top no-repeat,{svg(LEFT,look,False,still)} left bottom no-repeat}}\n" for a,look in (('.dark',DK),(':root:not(.dark)',LT)))
# behind the text column the grid drops to a faint trace, so narrow windows stay readable
m=f"linear-gradient(90deg,#000 max(0px,50% - {COLUMN+50}px),rgb(0 0 0/.2) max(0px,50% - {COLUMN}px),rgb(0 0 0/.2) min(100%,50% + {COLUMN}px),#000 min(100%,50% + {COLUMN+50}px))"
L[i-2:i+2]=['/* Kasumi Grid: one grid falls from the top right, a quieter one rises from the bottom left. */',sel+'{isolation:isolate;overflow:clip}',
 sel+'::before{content:"";position:absolute;inset:0;pointer-events:none;z-index:-1;-webkit-mask-image:'+m+';mask-image:'+m+'}',rules(False),'@media(prefers-reduced-motion:reduce){\n'+rules(True)+'}']; del L[f]
d['css']='\n'.join(L); d['name']='Kasumi Grid'; n=len(d['css']); print('css chars',n); assert n<100000
json.dump(d,open(sys.argv[1],'w'),ensure_ascii=False,indent=2)
