import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import texts as T
src, manifest, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
SR = 24000
raw = subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
x = np.frombuffer(raw, dtype=np.float32)
print('decoded', round(len(x)/SR,1), 's')
ABOUT = {'tara':'cheeky','bhola':'gruff and comic','kabir':'scheming','kamini':'dramatic','reyaansh':'angry','devrath':'crybaby',
 'saanvik':'hyped','raunak':'playful','niharika':'agitated','guddu':'news anchor','aura':'bored and sarcastic','neha':'candid',
 'raqib':'spooky','vector':'tech robot','saavi':'friendly'}
ORDER = list(ABOUT)
lines = {v:{} for v in ORDER}
n=0
for row in open(manifest):
    name, *parts = row.split()
    voice, kind = name.split('_')
    if kind.endswith('hg'): continue  # Hinglish plays the Devanagari recordings
    txt = T.texts(name)
    assert len(txt) == len(parts), name
    os.makedirs(f'{outdir}/{voice}', exist_ok=True)
    for i,(p,t) in enumerate(zip(parts, txt)):
        st, du = map(int, p.split(':'))
        a = int((st-30)*SR/1000); b = int((st+du+60)*SR/1000)
        clip = x[max(0,a):b].copy()
        f = int(0.01*SR); clip[:f] *= np.linspace(0,1,f); clip[-f:] *= np.linspace(1,0,f)
        fn = f'{kind}-{i+1:02d}.mp3'
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','48k',f'{outdir}/{voice}/{fn}'],input=clip.tobytes(),check=True)
        lines[voice][t] = f'voices/{voice}/{fn}'; n+=1
man = {'voices':[{'id':v,'name':v.capitalize(),'about':ABOUT[v]} for v in ORDER], 'borrow':['reyaansh','niharika','aura'], 'lines':lines}
json.dump(man, open(f'{outdir}/../voices.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('clips', n)
