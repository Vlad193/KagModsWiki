import os,re,json,sys
M=sys.argv[1].replace('\\','/').rstrip('/')
S=sys.argv[2]
def read(p):
    b=open(p,'rb').read()
    for e in ('utf-8-sig','cp1252'):
        try: return b.decode(e)
        except: pass
    return b.decode('latin1')
def nocomment(s):
    s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
    return '\n'.join(re.sub(r'(^|[^:"])//.*$',r'\1',l) for l in s.split('\n'))
blobs={};icons={};shops={}
files=[]
for d,_,fs in os.walk(M):
    if '.git' in d: continue
    for f in fs: files.append(os.path.join(d,f).replace('\\','/'))
for p in files:
    if p.endswith('.cfg'):
        t=read(p); 
        def g(k):
            m=re.search(r'^[ \t]*[@$]*(?:\w+[ \t]+)?'+re.escape(k)+r'[ \t]*=[ \t]*([^#\r\n]*)',t,re.M); return m.group(1).strip() if m else ''
        n=g('name')
        if not n: continue
        scr=[]
        for k in ('@$scripts','@$sprite_scripts','@$inventory_scripts','@$attachment_scripts','@$movement_scripts','@$shape_scripts','@$brain_scripts'):
            m=re.search(re.escape(k)+r'[ \t]*=((?:[^\n]*;\s*\n)*[^\n]*)',t)
            if m: scr+=re.findall(r'([\w&]+\.as)',m.group(1))
        fw=re.search(r'\$sprite_texture[ \t]*=[ \t]*(\S*)',t)
        blobs.setdefault(n,{'cfg':p[len(M)+1:],'inv':g('inventory_name'),'hp':g('health'),'sprite':g('$sprite_texture'),
          'w':g('s32_sprite_frame_width') or g('frame_width'),'h':g('s32_sprite_frame_height'),'iconf':g('inventory_icon'),'iconframe':g('inventory_icon_frame'),
          'iw':g('inventory_icon_frame_width'),'ih':g('inventory_icon_frame_height'),'scripts':sorted(set(scr)),
          'stack':g('max_quantity') or g('u16_maxquantity')})
asfiles={}
for p in files:
    if p.endswith('.as'): asfiles[p[len(M)+1:]]=nocomment(read(p))
for p,t in asfiles.items():
    for m in re.finditer(r'AddIconToken\s*\(\s*"(\$[^"]+\$)"\s*,\s*"([^"]+)"\s*,\s*Vec2f\(\s*([\d.]+)\s*,\s*([\d.]+)\s*\)\s*,\s*([^,\)]+)(?:,\s*([^\)]+))?\)',t):
        icons.setdefault(m.group(1),[m.group(2),float(m.group(3)),float(m.group(4)),m.group(5).strip()])
    if 'addShopItem' not in t: continue
    items=[]
    ms=list(re.finditer(r'ShopItem\w*@?\s*(\w+)\s*=\s*addShopItem\s*\(',t))
    for i,m in enumerate(ms):
        # args
        j=m.end();depth=1;q=None;args=[];cur=''
        while depth and j<len(t):
            c=t[j]
            if q:
                cur+=c
                if c=='\\': cur+=t[j+1];j+=1
                elif c==q:q=None
            elif c in '"\'': q=c;cur+=c
            elif c=='(':depth+=1;cur+=c
            elif c==')':
                depth-=1
                if depth: cur+=c
            elif c==',' and depth==1: args.append(cur.strip());cur=''
            else:cur+=c
            j+=1
        args.append(cur.strip())
        end=ms[i+1].start() if i+1<len(ms) else len(t)
        body=t[j:end]
        k=re.search(r'\n\s*void \w+\(',body)
        if k: body=body[:k.start()]
        reqs=[[a.strip().strip('"') for a in r.split(',',3)] for r in re.findall(r'AddRequirement\s*\(\s*\w+\.requirements\s*,\s*(.*?)\)\s*;',body)]
        def u(a):
            return ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"',a)) if a.startswith('"') else a
        items.append({'name':u(args[1]) if len(args)>1 else '','icon':u(args[2]) if len(args)>2 else '','blob':u(args[3]) if len(args)>3 else '',
            'desc':u(args[4]) if len(args)>4 else '','req':reqs,'crate':'spawnInCrate = true' in body})
    shops[p]=items
json.dump({'blobs':blobs,'icons':icons,'shops':shops},open(S+'/data.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(blobs),len(shops),sum(map(len,shops.values())),len(icons))

# the engineer's build menu
t=nocomment(read(M+'/Entities/Characters/Classes/Engineer/EngineerBlocks.as'))
a=nocomment(read(M+'/Entities/Characters/Classes/AdminBuilder/AdminBuilderBlocks.as'))
menu=[];seen=set()
for src in (t,a):
    ms=list(re.finditer(r'BuildBlock\s+\w+\s*\(\s*[^,]+,\s*"([^"]+)"\s*,\s*"[^"]*"\s*,\s*"((?:[^"\\]|\\.)*)"',src))
    for i,m in enumerate(ms):
        k=m.group(1)
        if k in seen: continue
        seen.add(k)
        body=src[m.end():ms[i+1].start() if i+1<len(ms) else len(src)]
        reqs=[[x.strip().strip('"') for x in r.split(',',3)] for r in re.findall(r'AddRequirement\s*\(\s*\w+\.reqs\s*,\s*(.*?)\)\s*;',body)]
        menu.append([k,m.group(2).split('\\n')[0],reqs])
json.dump(menu,open(S+'/blocks.json','w',encoding='utf-8'),indent=1)
print('build menu',len(menu))
