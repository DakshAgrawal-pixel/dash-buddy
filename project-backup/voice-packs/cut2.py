# usage: cut2.py combined.mp3 manifest2.txt packs2.json audio_dir
import sys, os, json, subprocess, numpy as np
src, manifest, packs, audio = sys.argv[1:5]
PK = json.load(open(packs, encoding='utf-8'))
SKIP = {('tara_hdnew-sass', 7), ('tara_hdnew-sass', 8)}  # uncertain cut
SR = 24000
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout, np.float32)
vj = f'{audio}/voices.json'; man = json.load(open(vj, encoding='utf-8')); n = 0
for row in open(manifest):
    name, *parts = row.split(); voice, kind = name.split('_')
    T = PK[kind]; assert len(T) == len(parts), name
    os.makedirs(f'{audio}/voices/{voice}', exist_ok=True)
    for i, (p, t) in enumerate(zip(parts, T)):
        if (name, i) in SKIP: continue
        st, du = map(int, p.split(':'))
        clip = x[max(0, int((st-30)*SR/1000)):int((st+du+60)*SR/1000)].copy()
        f = int(.01*SR); clip[:f] *= np.linspace(0,1,f); clip[-f:] *= np.linspace(1,0,f)
        fn = f'{kind}-{i+1:02d}.mp3'
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','48k',f'{audio}/voices/{voice}/{fn}'], input=clip.tobytes(), check=True)
        man['lines'][voice][t] = f'voices/{voice}/{fn}'; n += 1
json.dump(man, open(vj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('clips', n)
