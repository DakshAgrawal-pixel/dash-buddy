import koko,json,soundfile as sf,os,subprocess
L=json.load(open('lines.json'));os.makedirs('raw',exist_ok=True)
for k in ('meme','hd','en'):
    for i,x in enumerate(L[k],1):
        f=f'raw/{k}-{i:02d}.wav'
        if os.path.exists(f): continue
        a,p,m=koko.say(x,32,1.05,'en' if k=='en' else 'hi')
        sf.write(f,a,24000)
        if m: print(f,m,flush=True)
print('done',flush=True)
