import json,base64,os,hashlib,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
h=open('src/index.src.html').read()
for k,v in json.load(open('src/paths.json')).items(): h=h.replace(f'@@{k}@@',v)
h=h.replace('@@FONTS@@','\n'.join(f"@font-face{{font-family:Poppins;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b(f'src/fonts/{w}.woff2')})}}" for w in(400,500,600,700)))
h=h.replace('@@LOGO@@','data:image/png;base64,'+b('src/logo.png')).replace('@@PAIC@@','data:image/png;base64,'+b('src/paic.png'))
assert '@@' not in h
open('index.html','w').write(h);print(len(h))
