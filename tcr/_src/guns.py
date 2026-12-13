import re,json,os,sys
M=sys.argv[1].replace('\\','/').rstrip('/')
S=sys.argv[2]
d=json.load(open(S+'/data.json',encoding='utf-8'))
def rd(p):
    t=open(p,'rb').read().decode('utf-8-sig','replace')
    t=re.sub(r'/\*.*?\*/','',t,flags=re.S)
    return '\n'.join(re.sub(r'(^|[^:"])//.*$',r'\1',l) for l in t.split('\n'))
guns={}
for n,b in d['blobs'].items():
    for s in b['scripts']:
        dirp=os.path.dirname(M+'/'+b['cfg'])
        c=[dirp+'/'+s]
        if os.path.exists(c[0]):
            t=rd(c[0])
            if 'GunSettings' in t:
                st=dict(re.findall(r'settings\.(\w+)\s*=\s*([^;]+);',t))
                extra=dict(re.findall(r'this\.set_(?:u32|f32|u8|s32|bool|string)\("(\w+)"\s*,\s*([^\)]+)\)',t))
                guns[n]={'st':st,'extra':extra,'file':b['cfg'],'inv':b['inv']}
json.dump(guns,open(S+'/guns.json','w'),indent=1)
