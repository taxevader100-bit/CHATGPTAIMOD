"""War Room generator: writes the offensive planner for every nation in NATIONS.

Run from anywhere:  python tools/war_room.py [--out FOLDER]
Needs numpy, scipy and Pillow. How to add a nation: HANDOVER.md, section "War Room".
Everything it writes is overwritten on each run, so change this file and not the output.
"""
import argparse, glob, os, re, shutil
import numpy as np
import scipy.ndimage as nd
from PIL import Image, ImageDraw, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/") + "/"
FONT = "C:/Windows/Fonts/arialbd.ttf"

# number, name, states, flags, neighbours. Regions that touch on the map are linked
# automatically, so neighbours only has to list links over water.
# Flags: b = open from cfg["base"], n = open from cfg["coast"], s = open once cfg["south"] is true.
JAP_SECTORS = [
    (1, 'North China', (608, 609, 614, 611, 597, 743, 615, 621, 746), 'bn', (2,)),
    (2, 'Central China', (613, 598, 606, 596, 749, 607, 622, 744, 620, 600), 'n', (1, 3, 4)),
    (3, 'South China', (602, 595, 593, 592, 599, 594, 728, 326, 729, 591), 'n', (2, 4, 5)),
    (4, 'West China', (605, 603, 748, 750, 751, 752, 325, 747, 601), '', (2, 3, 5, 6, 15, 16)),
    (5, 'Tonkin', (671,), 's', (3, 4, 6, 7)),
    (6, 'Laos', (670,), '', (4, 5, 7, 8, 9, 10, 11, 15)),
    (7, 'Saigon', (286,), 's', (5, 6, 8)),
    (8, 'Cambodia', (741,), '', (6, 7, 9, 10)),
    (9, 'Bangkok', (289,), 's', (6, 8, 10, 11, 12, 14)),
    (10, 'Isan', (868,), '', (6, 8, 9)),
    (11, 'Chiang Mai', (869,), '', (6, 9, 10, 14, 15)),
    (12, 'Kra Isthmus', (724,), 's', (9, 13, 14)),
    (13, 'Singapore', (336,), '', (12,)),
    (14, 'Rangoon', (288,), '', (9, 11, 12, 15, 16, 17)),
    (15, 'Mandalay', (640,), '', (4, 6, 11, 14, 16)),
    (16, 'Assam', (432, 434), '', (4, 14, 15, 17)),
    (17, 'Bengal', (430, 431, 324), '', (14, 16, 18, 19)),
    (18, 'Bihar', (435, 323), '', (17, 19, 20, 21, 26)),
    (19, 'Orissa', (426,), '', (17, 18, 26, 28, 30)),
    (20, 'Lucknow', (438,), '', (18, 21, 23, 26)),
    (21, 'Delhi', (439, 437), '', (18, 20, 22, 23, 26, 27)),
    (22, 'Punjab', (440, 441, 442, 787), '', (21, 23, 24, 25)),
    (23, 'Rajputana', (433,), '', (20, 21, 22, 24, 27)),
    (24, 'Sind', (443,), '', (22, 23, 25, 27)),
    (25, 'Baluchistan', (444, 445), '', (22, 24)),
    (26, 'Central Provinces', (436,), '', (18, 19, 20, 21, 27, 28)),
    (27, 'Bombay', (429, 428, 321), '', (21, 23, 24, 26, 28, 29)),
    (28, 'Hyderabad', (427,), '', (19, 26, 27, 29, 30)),
    (29, 'Mysore', (425,), '', (27, 28, 30)),
    (30, 'Madras', (424, 423, 320), '', (19, 28, 29)),
    (31, 'Ceylon', (422,), 's', (30,)),
    (32, 'Northern Luzon', (623,), 's', (33,)),
    (33, 'Manila', (327,), '', (32, 34)),
    (34, 'Visayas', (624, 625, 628), '', (33, 36)),
    (35, 'Palawan', (626,), '', (33, 37)),
    (36, 'Mindanao', (627,), 's', (34,)),
    (37, 'British Borneo', (333,), 's', (35, 38)),
    (38, 'Dutch Borneo', (334, 920), '', (37,)),
    (39, 'Sumatra', (672, 917), '', (13,)),
    (40, 'Java', (335, 918), '', (38, 39)),
    (41, 'Celebes', (673,), '', (36, 38)),
    (42, 'Moluccas', (668,), '', (36, 41)),
    (43, 'Timor', (667, 721), '', (40, 42)),
    (44, 'West New Guinea', (669,), '', (42, 45, 46)),
    (45, 'Lae', (919,), '', (44, 46, 47)),
    (46, 'Port Moresby', (523,), '', (44, 45)),
    (47, 'Rabaul', (737,), 's', (45,)),
    (48, 'Solomons', (634,), '', (47,)),
    (49, 'Darwin', (520,), '', (43, 44, 50, 51)),
    (50, 'Kimberley', (870,), '', (49,)),
    (51, 'Cape York', (872,), '', (46, 49)),
]

# ev: first event id (use 200, 400, ...). art: file prefix for the pictures ("" is Japan's).
# crop: part of provinces.bmp shown, left top right bottom, 1.6 times as wide as high.
# ai: how much the AI wants each region (default 10). loc: replaces texts, for example {"st_prep": "..."}.
NATIONS = {
    "JAP": {
        'ev': 0,
        'puppet': 'MIN',
        'base': 'OR = { 610 = { gpt_op_side_JAP = yes } 717 = { gpt_op_side_JAP = yes } 716 = { gpt_op_side_JAP = yes } }',
        'coast': '524 = { gpt_op_side_JAP = yes }',
        'south': 'has_completed_focus = JAP_nanshin_ron',
        'war': 'has_war = yes',
        'title': 'THE WAR ROOM: OFFENSIVES IN ASIA',
        'fronts': ('Too Many Fronts', 'Every army has asked for the same lorries. Where nobody has planned an offensive, the attack goes in on foot.\\n\\n§YPlan offensives in the War Room to give an area what it needs.§!'),
        'ai': {1: 60, 2: 60, 3: 40, 4: 20, 9: 20, 12: 60, 13: 60, 14: 60, 15: 50, 16: 30, 17: 25, 32: 60, 33: 60, 36: 40, 37: 40, 38: 35, 39: 45, 40: 50, 47: 35, 48: 25, 45: 25, 46: 25},
        'art': '',
        'crop': (3780, 760, 5380, 1760),
        'button_date': '1936.12.1',
        'sectors': JAP_SECTORS,
    },
}

TOK = re.compile('"(?:\\\\.|[^"\\\\])*"|[{}]|[<>=]+|[^\\s{}<>="]+')
PAL = [(150, 120, 84), (126, 132, 88), (160, 136, 96), (134, 112, 96), (148, 142, 104), (120, 118, 92)]


def pretty(s, ind):
    T = TOK.findall(s)
    out = []
    i = 0
    d = ind
    while i < len(T):
        t = T[i]
        if t == '}':
            d -= 1
            out.append('\t' * d + '}')
            i += 1
        elif i + 2 < len(T) + 0 and i + 1 < len(T) and (T[i + 1] in ('=', '<', '>')):
            if T[i + 2] == '{':
                out.append('\t' * d + f'{t} {T[i + 1]} {{')
                d += 1
                i += 3
            else:
                out.append('\t' * d + f'{t} {T[i + 1]} {T[i + 2]}')
                i += 3
        else:
            out.append('\t' * d + t)
            i += 1
    assert d == ind, (d, ind, s[:200])
    return '\n'.join(out)

def rd(p):
    return open(p, encoding='utf-8-sig', errors='replace').read()

def write(p, t, bom=False):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='') as fh:
        fh.write(t.replace('\r\n', '\n').replace('\n', '\r\n'))

def cif(*pairs, els=None):
    o_ = []
    for k, (c, b) in enumerate(pairs):
        o_.append(f"{('if' if k == 0 else 'else_if')} = {{ limit = {{ {c} }} {b} }}")
    if els:
        o_.append(f'else = {{ {els} }}')
    return ' '.join(o_)

def sv(v, x):
    return f'set_variable = {{ {v} = {x} }}'

def av(v, x):
    return f'add_to_variable = {{ {v} = {x} }}'

def ck(v, op, x):
    return f'check_variable = {{ {v} {op} {x} }}'


def load_map():
    colour = {}
    for l in rd(R + "map/definition.csv").splitlines():
        c = l.split(";")
        if len(c) > 4 and c[0].isdigit():
            colour[(int(c[1]) << 16) | (int(c[2]) << 8) | int(c[3])] = int(c[0])
    state = np.zeros(max(colour.values()) + 1, int)
    for f in glob.glob(R + "history/states/*.txt"):
        t = re.sub(r"#[^\n]*", "", rd(f))
        i = int(re.search(r"\bid\s*=\s*(\d+)", t).group(1))
        for p in re.search(r"provinces\s*=\s*\{([^}]*)\}", t).group(1).split():
            state[int(p)] = i
    names = {}
    for f in sorted(glob.glob(R + "localisation/**/*l_english.yml", recursive=True), key=lambda f: "/replace/" in f.replace("\\", "/")):
        names.update(re.findall(r'^\s*(STATE_\d+):\d*\s*"(.*)"', rd(f), re.M))
    return colour, state, names


def render(cfg, SEC, colour, state, od):
    art = cfg["art"]
    x0, y0, x1, y1 = cfg["crop"]
    assert abs((x1 - x0) / (y1 - y0) - 1.6) < .01, "crop must be 1.6 times as wide as high"
    pmx = np.array(Image.open(R + "map/provinces.bmp").convert("RGB")).astype(np.int64)[y0:y1, x0:x1]
    kk = (pmx[..., 0] << 16) | (pmx[..., 1] << 8) | pmx[..., 2]
    u, inv = np.unique(kk, return_inverse=True)
    sub = state[np.array([colour.get(int(z), 0) for z in u])[inv].reshape(kk.shape)]
    sec_of = {}
    for k, n, ss, *_ in SEC:
        for s in ss:
            assert s not in sec_of, f"state {s} is in two regions"
            sec_of[s] = k
    SC = 1056 / (x1 - x0); MW, MH = 1056, 660
    secm=np.zeros(sub.shape,int)
    for s,k in sec_of.items(): secm[sub==s]=k
    bp=np.zeros(sub.shape+(3,),np.uint8); bp[:]=(20,42,62); bp[sub>0]=(92,90,80)
    for k,*_ in SEC: bp[secm==k]=PAL[k%6]
    def edges(a): e=np.zeros(a.shape,bool); e[:-1]|=a[:-1]!=a[1:]; e[:,:-1]|=a[:,:-1]!=a[:,1:]; return e
    ed=edges(sub); bp[ed&(sub>0)]=(bp[ed&(sub>0)]*.8).astype(np.uint8); bp[nd.binary_dilation(edges(secm))&(sub>0)]=(44,36,26)
    bg=Image.new("RGB",(WINW,WINH),(30,24,20)); g_=Image.linear_gradient("L").resize((WINW,WINH)); bg=Image.composite(Image.new("RGB",bg.size,(12,9,8)),bg,g_); bg.paste(Image.fromarray(bp).resize((MW,MH),Image.LANCZOS),(MX,MY)); d_=ImageDraw.Draw(bg)
    for a,c in ((0,(20,16,10)),(2,(176,142,74)),(4,(96,74,34))): d_.rectangle([a,a,WINW-1-a,WINH-1-a],outline=c,width=2)
    d_.rectangle([12,12,WINW-13,48],fill=(26,14,12),outline=(176,142,74)); d_.rectangle([MX-1,MY-1,MX+MW,MY+MH],outline=(176,142,74),width=2); d_.rectangle([PX,54,WINW-14,MY+MH],fill=(22,18,16),outline=(120,96,54))
    CT={}
    for k,*_ in SEC:
        m_=secm==k; D=nd.distance_transform_edt(np.pad(m_,1))[1:-1,1:-1]; y,x=np.unravel_index(np.argmax(D),D.shape); assert m_.any(),k; CT[k]=(MX+int(x*SC),MY+int(y*SC))
    f9=ImageFont.truetype(FONT,13)
    boxes=[(CT[k][0]-12,CT[k][1]-12,CT[k][0]+12,CT[k][1]+12) for k in CT]
    for k,n_,*_ in sorted(SEC,key=lambda z:-len(z[1])):
        x,y=CT[k]; w_=d_.textlength(n_,font=f9); best=None
        for dx,dy,c0 in ((-w_/2,13,0),(-w_/2,-28,1),(15,-8,1),(-w_-15,-8,1),(-w_/2+30,14,2),(-w_/2-30,14,2),(-w_/2+30,-28,2),(-w_/2-30,-28,2),(12,8,2),(-w_-12,8,2),(12,-24,2),(-w_-12,-24,2),(-w_/2,26,4),(-w_/2,-42,4)):
            X=x+dx; Y=y+dy; X=min(max(X,MX+3),MX+MW-4-w_); Y=min(max(Y,MY+2),MY+MH-18); bx=(X-2,Y-1,X+w_+2,Y+15)
            ov=sum(max(0,min(bx[2],q_[2])-max(bx[0],q_[0]))*max(0,min(bx[3],q_[3])-max(bx[1],q_[1])) for q_ in boxes)
            if best is None or ov*3+c0*6<best[0]: best=(ov*3+c0*6,X,Y,bx,ov)
        boxes.append(best[3]); d_.text((best[1],best[2]),n_,font=f9,fill=(250,240,212),stroke_width=2,stroke_fill=(20,14,10))
    bg.convert("RGBA").save(od+art+"offensive_bg.dds"); OV={}
    for k,*_ in SEC:
        m_=Image.fromarray(((secm==k)*255).astype(np.uint8)).resize((MW,MH),Image.LANCZOS); bb=m_.getbbox(); a=np.array(m_.crop(bb)); OV[k]=(MX+bb[0],MY+bb[1])
        for nm,c,al in (("act",(235,180,40),.55),("sel",(255,255,255),.40)):
            im=np.zeros(a.shape+(4,),np.uint8); im[...,:3]=c; im[...,3]=(a*al).astype(np.uint8); Image.fromarray(im).save(od+f"{art}op_{nm}{k}.dds")
    touch = {k: set() for k, *_ in SEC}
    for a, b in ((secm[:-1], secm[1:]), (secm[:, :-1], secm[:, 1:])):
        m = (a != b) & (a > 0) & (b > 0)
        for i, j in set(zip(a[m].tolist(), b[m].tolist())):
            touch[i].add(j); touch[j].add(i)
    return OV, CT, [(k, n, ss, fl, tuple(sorted(set(nb) | touch[k]))) for k, n, ss, fl, nb in SEC]


MX, MY = 17, 54
WINW, WINH = 1400, 732
PX = MX + 1056 + 12


def planner(t, cfg, SEC, OV, CT, LOC):
    P=f"{t}_op_"; art=cfg["art"]; K_={}; side=f"gpt_op_side_{t}"
    ov=cfg["puppet"]; tr=[f"# State scope: held by {t} or its side.\n{side} = {{\n"+pretty(f"controller = {{ OR = {{ tag = {t} is_subject_of = {t} is_in_faction_with = {t} }} }}",1)+"\n}"]
    st={k:ss for k,_,ss,_,_ in SEC}
    for k,n_,ss,fl_,nb in SEC:
        tr.append(f"{P}held_{k} = {{\n"+pretty(" ".join(f"{s} = {{ {side} = yes }}" for s in ss),1)+"\n}")
        reach=[f"{s} = {{ {side} = yes }}" for s in ss]+[f"{s} = {{ {side} = yes }}" for z in nb for s in st[z]]
        if "b" in fl_: reach.append(cfg["base"])
        if "n" in fl_: reach.append(cfg["coast"])
        if "s" in fl_: reach.append(cfg["south"])
        tr.append(f"# {n_}: something left to take, and a border, coast or road that leads there.\n{P}can_{k} = {{\n"+pretty(f"NOT = {{ {P}held_{k} = yes }} OR = {{ "+" ".join(reach)+" }",1)+"\n}")
    fx={}
    fx[P+"open"]=sv(f"{t}_op_window",1)
    fx[P+"close"]=sv(f"{t}_op_window",0)
    for k,*_ in SEC: fx[f"{P}pick_{k}"]=sv(P+"target",k)
    for z,cost in ((1,10),(2,20)):
        fx[f"{P}order_{z}"]=f"{av(P+'points',-cost)} {av(P+'active',1)} "+cif(*[(ck(P+"target","=",k),f"{sv(f'{P}state_{k}',1)} {sv(f'{P}size_{k}',z)} country_event = {{ id = gpt_offensive.{cfg['ev']+k} days = 10 }}") for k,*_ in SEC])
    adds=lambda ss,m,own:" ".join(f"{s} = {{ add_dynamic_modifier = {{ modifier = {m} scope = {own} days = 60 }} }}" for s in ss)
    for k,n_,ss,*_ in SEC:
        body=lambda own:cif((ck(f"{P}size_{k}","=",2),adds(ss,"gpt_offensive_major",own)))+f" else = {{ {adds(ss,'gpt_offensive_limited',own)} }}"
        fx[f"{P}begin_{k}"]=sv(f"{P}state_{k}",2)+" "+body(t)+(f" if = {{ limit = {{ {ov} = {{ exists = yes is_subject_of = {t} }} }} {body(ov)} }}" if ov else "")
        fx[f"{P}end_{k}"]=sv(f"{P}state_{k}",0)+" "+av(P+"active",-1)
    w_=" ".join(f"{cfg['ai'].get(k,10)} = {{ modifier = {{ factor = 0 NOT = {{ {P}can_{k} = yes }} }} modifier = {{ factor = 0 check_variable = {{ {P}state_{k} > 0 }} }} {sv(P+'target',k)} }}" for k,*_ in SEC)
    fx[P+"monthly"]=f"{av(P+'points',8)} {av(P+'points',P+'income')} clamp_variable = {{ var = {P}points min = 0 max = 100 }} if = {{ limit = {{ {cfg['war']} NOT = {{ has_idea = {P}fronts_idea }} }} add_ideas = {P}fronts_idea }} else_if = {{ limit = {{ NOT = {{ {cfg['war']} }} has_idea = {P}fronts_idea }} remove_ideas = {P}fronts_idea }} if = {{ limit = {{ is_ai = yes {cfg['war']} check_variable = {{ {P}active < 3 }} check_variable = {{ {P}points > 9 }} }} {sv(P+'target',0)} random_list = {{ 1 = {{ }} {w_} }} if = {{ limit = {{ check_variable = {{ {P}target > 0 }} check_variable = {{ {P}points > 19 }} }} {P}order_2 = yes }} else_if = {{ limit = {{ check_variable = {{ {P}target > 0 }} }} {P}order_1 = yes }} }}"
    B221="GFX_button_221x34"; B123="GFX_button_123x34"
    L=[]; T=[]
    def ico(n,s,x,y,c): L.append(f'\t\ticonType = {{\n\t\t\tname = "{n}"\n\t\t\tspriteType = "{s}"\n\t\t\tposition = {{ x = {x} y = {y} }}\n\t\t}}'); T.append((n+"_visible",c))
    def txt(n,k,x,y,w,h,f="hoi_18mbs",fm="left"): L.append(f'\t\tinstantTextBoxType = {{\n\t\t\tname = "{n}"\n\t\t\tposition = {{ x = {x} y = {y} }}\n\t\t\tfont = "{f}"\n\t\t\ttext = "{k}"\n\t\t\tmaxWidth = {w}\n\t\t\tmaxHeight = {h}\n\t\t\tfixedsize = yes\n\t\t\tformat = {fm}\n\t\t}}')
    def btn(n,k,x,y,s,tip=""): L.append(f'\t\tbuttonType = {{\n\t\t\tname = "{n}"\n\t\t\tspriteType = "{s}"\n\t\t\tposition = {{ x = {x} y = {y} }}\n\t\t\tclicksound = click_default\n\t\t\tbuttonText = "{k}"\n\t\t\tbuttonFont = "hoi_18mbs"\n'+(f'\t\t\tpdx_tooltip = "{tip}"\n' if tip else "")+"\t\t}")
    E={}
    for k,*_ in SEC: ico(f"act{k}",f"GFX_saga_{art}op_act{k}",*OV[k],f"check_variable = {{ {P}state_{k} > 0 }}"); ico(f"sel{k}",f"GFX_saga_{art}op_sel{k}",*OV[k],f"check_variable = {{ {P}target = {k} }}")
    for k,*_ in SEC:
        x,y=CT[k]; ico(f"own{k}","GFX_saga_red_on",x-11,y-11,f"{P}held_{k} = yes"); ico(f"open{k}","GFX_saga_gold_on",x-11,y-11,f"{P}can_{k} = yes"); ico(f"shut{k}","GFX_saga_blue_on",x-11,y-11,f"NOT = {{ {P}held_{k} = yes }} NOT = {{ {P}can_{k} = yes }}")
        btn(f"sec{k}",P+"blank",x-13,y-13,"GFX_saga_node",f"{P}tt{k}"); E[f"sec{k}"]=f"{P}pick_{k}"
    X=PX+12; W=WINW-14-PX-24
    txt("title",P+"title",20,18,1360,30,"hoi_24header","center"); txt("points",P+"points_text",X,72,W,26,"hoi_24header"); txt("income",P+"income_text",X,108,W,24,"hoi_20b"); txt("active",P+"active_text",X,134,W,24,"hoi_20b")
    txt("sel",f"[Get{t}OpTarget]",X,184,W,30,"hoi_24header"); txt("status",f"[Get{t}OpStatus]",X,222,W,80,"hoi_20b")
    txt("legend",P+"legend",X,300,W,60,"hoi_20b"); txt("help",P+"help",X,364,W,112,"hoi_18mbs")
    tgt=lambda c:"OR = { "+" ".join(f"AND = {{ check_variable = {{ {P}target = {k} }} {c(k)} }}" for k,*_ in SEC)+" }"
    ok=tgt(lambda k:f"check_variable = {{ {P}state_{k} = 0 }} {P}can_{k} = yes")
    for n,z,y,c in (("limited",1,540,9),("major",2,582,19)): btn(n,f"{P}{n}",X+36,y,B221,f"{P}{n}_tt"); E[n]=f"{P}order_{z}"; T.append((n+"_click_enabled",f"check_variable = {{ {P}points > {c} }} check_variable = {{ {P}active < 3 }} {ok}"))
    btn("leave",P+"leave",X+85,640,B123); E["leave"]=P+"close"
    gui="guiTypes = {\n\tcontainerWindowType = {\n"+f'\t\tname = "{P}window_gui"\n\t\tposition = {{ x = 0 y = 0 }}\n\t\tsize = {{ width = {WINW} height = {WINH} }}\n\t\torientation = center\n\t\torigo = center\n\t\tmoveable = yes\n\t\tclick_to_front = yes\n\t\tclipping = no\n\t\tbackground = {{\n\t\t\tname = "Background"\n\t\t\tspriteType = "GFX_saga_{art}offensive_bg"\n\t\t}}\n'+"\n".join(L)+"\n\t}\n}\n"
    sg=f"scripted_gui = {{\n\t{P}gui = {{\n\t\tcontext_type = player_context\n\t\twindow_name = \"{P}window_gui\"\n\t\tvisible = {{ is_ai = no tag = {t} check_variable = {{ {P}window = 1 }} }}\n\t\tai_enabled = {{ always = no }}\n\t\ttriggers = {{\n"+"".join(f"\t\t\t{n} = {{ {c} }}\n" for n,c in T)+"\t\t}\n\t\teffects = {\n"+"".join(f"\t\t\t{n}_click = {{ {e_} = yes }}\n" for n,e_ in E.items())+"\t\t}\n\t}\n}\n"
    dt=[(f"Get{t}OpTarget",[(f"check_variable = {{ {P}target = {k} }}",f"{P}n{k}") for k,*_ in SEC]+[("always = yes",P+"n0")]),
        (f"Get{t}OpStatus",[(tgt(lambda k:f"check_variable = {{ {P}state_{k} = 1 }}"),P+"st_prep"),(tgt(lambda k:f"check_variable = {{ {P}state_{k} = 2 }}"),P+"st_live"),(tgt(lambda k:f"{P}held_{k} = yes"),P+"st_held"),(tgt(lambda k:f"{P}can_{k} = yes"),P+"st_open"),(f"check_variable = {{ {P}target > 0 }}",P+"st_shut"),("always = yes",P+"st_none")])]
    K_.update({P+"blank":" ",P+"title":cfg["title"],P+"points_text":f"Offensive points: §Y[?{P}points|0]§! / 100",P+"income_text":f"Each month: 8 + [?{P}income|0]",P+"active_text":f"Offensives running: [?{P}active|0] of 3",P+"n0":"No region chosen",P+"st_none":"Click a lamp on the map.",P+"st_prep":"§YGuns, rice and boots are moving up. The attack opens 10 days after the order.§!",P+"st_live":"§GThe offensive is under way. It lasts 60 days.§!",P+"st_held":"This region is in our hands.",P+"st_open":"§GWe can reach it.§! Choose the size of the offensive.",P+"st_shut":"§ROut of reach.§! Take the region next to it first.",
     P+"legend":"Gold: can be attacked. Red: ours. Blue: out of reach.",P+"help":"At war our armies attack at §R-10%§! where nothing is planned. A planned region gives its bonus on that ground only. Three may run at once, so push one step at a time.",P+"limited":"Limited offensive (10)",P+"major":"Major offensive (20)",P+"leave":"Leave",
     P+"limited_tt":"§G+15%§! army attack in this region for 60 days, after 10 days of preparation.",P+"major_tt":"§G+25%§! army attack and §G+10%§! speed in this region for 60 days, after 10 days of preparation.",
     P+"points_tt":"Offensive points: $RIGHT|+=0$",P+"income_tt":"Offensive points each month: $RIGHT|+=0$",P+"fronts_idea":cfg["fronts"][0],P+"fronts_idea_desc":cfg["fronts"][1]})
    for k,n_,ss,*_ in SEC: K_[f"{P}n{k}"]=n_; K_[f"{P}tt{k}"]=f"§Y{n_}§!\\n"+", ".join(LOC.get(f"STATE_{s}","") for s in ss)
    K_.update({P+k:v for k,v in cfg.get('loc',{}).items()})
    return dict(tr=tr,fx=fx,gui=gui,sg=sg,dt=dt,loc=K_,E=E,T=T)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=R, help="write here instead of the mod (for trying things out)")
    O = ap.parse_args().out.replace("\\", "/").rstrip("/") + "/"
    od = O + "gfx/interface/saga_games/"
    os.makedirs(od, exist_ok=True)
    colour, state, LOC = load_map()
    P = {}
    for t, cfg in NATIONS.items():
        OV, CT, SEC = render(cfg, cfg["sectors"], colour, state, od)
        assert max(k for k, *_ in SEC) < 100, "event ids allow 99 regions per nation"
        P[t] = dict(planner(t, cfg, SEC, OV, CT, LOC), sec=SEC, cfg=cfg)
        P[t]["loc"].update({f"{t}_op_open_decision": "Enter the War Room", f"{t}_op_open_decision_desc": "Plan offensives region by region."})
    pics = []
    for t, p in P.items():
        for n in ["offensive_bg"] + [f"op_{a}{k}" for k, *_ in p["sec"] for a in ("act", "sel")]:
            n = p["cfg"]["art"] + n
            pics.append(f'\tspriteType = {{\n\t\tname = "GFX_saga_{n}"\n\t\ttexturefile = "gfx/interface/saga_games/{n}.dds"\n\t}}')
    write(O + "interface/gpt_offensives.gfx", "spriteTypes = {\n" + "\n".join(pics) + "\n}\n")

    def small(name, key, x):
        return f'\tcontainerWindowType = {{\n\t\tname = "{name}"\n\t\tposition = {{ x = {x} y = 66 }}\n\t\tsize = {{ width = 221 height = 34 }}\n\t\torientation = upper_right\n\t\tclipping = no\n\t\tbuttonType = {{\n\t\t\tname = "open"\n\t\t\tspriteType = "GFX_button_221x34"\n\t\t\tposition = {{ x = 0 y = 0 }}\n\t\t\tclicksound = click_default\n\t\t\tbuttonText = "{key}"\n\t\t\tbuttonFont = "hoi_18mbs"\n\t\t}}\n\t}}\n'

    def btn(n, w, vis, ef):
        return f'\t{n} = {{\n\t\tcontext_type = player_context\n\t\twindow_name = "{w}"\n\t\tvisible = {{ {vis} }}\n\t\tai_enabled = {{ always = no }}\n\t\teffects = {{\n\t\t\topen_click = {{ {ef} }}\n\t\t}}\n\t}}\n'

    inner = lambda s: s.rstrip()[s.index("{\n") + 2:-1]
    write(O + "interface/gpt_offensives.gui", "guiTypes = {\n" + "".join(inner(p["gui"]) for p in P.values()) + small("gpt_war_room_button", "gpt_war_room_open", -560) + small("gpt_pacific_map_button", "gpt_pacific_map_open", -800) + "}\n")
    sg = "".join(inner(p["sg"]) + btn(f"{t}_op_button_gui", "gpt_war_room_button", f"is_ai = no tag = {t} date > {p['cfg']['button_date']} NOT = {{ check_variable = {{ {t}_op_window = 1 }} }}", f"{t}_op_open = yes") for t, p in P.items())
    # The Pacific map button lives in the same window file.
    for t in ("USA", "JAP"):
        sg += btn(f"{t}_pb_button_gui", "gpt_pacific_map_button", f"is_ai = no tag = {t} date > 1940.6.1 NOT = {{ check_variable = {{ {t}_mg_open > 0 }} }} NOT = {{ gpt_no_asia = yes }}", f"{t}_mg_pacific_start = yes")
    write(O + "common/scripted_guis/gpt_offensives.txt", "scripted_gui = {\n" + sg + "}\n")
    hdr = "# Written by tools/war_room.py. Change the tables there, not this file.\n"
    write(O + "common/scripted_triggers/gpt_offensives_triggers.txt", hdr + "\n".join("\n".join(p["tr"]) for p in P.values()) + "\n")
    write(O + "common/scripted_effects/gpt_offensives_effects.txt", hdr + "\n".join(f"{k} = {{\n{pretty(v, 1)}\n}}" for p in P.values() for k, v in p["fx"].items()) + "\n")
    write(O + "common/scripted_localisation/gpt_offensives_loc.txt", "\n".join("defined_text = {\n\tname = " + n + "\n" + "\n".join(f"\ttext = {{\n\t\ttrigger = {{\n{pretty(c, 3)}\n\t\t}}\n\t\tlocalization_key = {k}\n\t}}" for c, k in tt) + "\n}" for p in P.values() for n, tt in p["dt"]) + "\n")
    hid = lambda i, b: f"\ncountry_event = {{\n\tid = gpt_offensive.{i}\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n{pretty(b, 2)}\n\t}}\n}}\n"
    write(O + "events/gpt_offensives_events.txt", "add_namespace = gpt_offensive\n" + "".join(hid(p["cfg"]["ev"] + k, f"{t}_op_begin_{k} = yes country_event = {{ id = gpt_offensive.{p['cfg']['ev'] + 100 + k} days = 60 }}") + hid(p["cfg"]["ev"] + 100 + k, f"{t}_op_end_{k} = yes") for t, p in P.items() for k, *_ in p["sec"]))
    write(O + "common/on_actions/gpt_offensives_on_actions.txt", "on_actions = {\n" + "".join(f"\ton_monthly_{t} = {{\n\t\teffect = {{\n\t\t\t{t}_op_monthly = yes\n\t\t}}\n\t}}\n" for t in P) + "}\n")
    write(O + "common/decisions/gpt_offensives_decisions.txt", "gpt_war_room = {\n" + "".join(f"\t{t}_op_open_decision = {{\n\t\ticon = generic_operation\n\t\tallowed = {{ original_tag = {t} }}\n\t\tvisible = {{ is_ai = no tag = {t} }}\n\t\tavailable = {{ NOT = {{ check_variable = {{ {t}_op_window = 1 }} }} }}\n\t\tcost = 0\n\t\tfire_only_once = no\n\t\tdays_re_enable = 0\n\t\tai_will_do = {{ factor = 0 }}\n\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = gpt_war_room_tt\n\t\t\thidden_effect = {{ {t}_op_open = yes }}\n\t\t}}\n\t}}\n" for t in P) + "}\n")
    any_ = lambda k: f"{k} = {next(iter(P))}" if len(P) == 1 else "OR = { " + " ".join(f"{k} = {t}" for t in P) + " }"
    write(O + "common/decisions/categories/gpt_offensives_categories.txt", f"gpt_war_room = {{\n\ticon = generic_propaganda\n\tpriority = 90\n\tallowed = {{ {any_('original_tag')} }}\n\tvisible = {{ is_ai = no {any_('tag')} }}\n}}\n")
    esc = lambda v: v.replace('\\"', '"').replace('"', '\\"')
    write(O + "localisation/english/replace/gpt_offensives_l_english.yml", "l_english:\n" + "".join(f' {k}:0 "{esc(v)}"\n' for p in P.values() for k, v in p["loc"].items()), bom=True)
    for t, p in P.items():
        print(t, len(p["sec"]), "regions")
        h = glob.glob(R + f"history/countries/{t} - *.txt")
        if not h or f"{t}_op_points" not in rd(h[0]):
            print(f"  still to do by hand: set {t}_op_points = 20 and {t}_op_income = 0 in the history file, and define the idea {t}_op_fronts_idea")


if __name__ == "__main__":
    main()
