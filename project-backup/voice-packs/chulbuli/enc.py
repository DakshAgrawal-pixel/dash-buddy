import json,subprocess,os
from concurrent.futures import ThreadPoolExecutor as T
R='/home/user/dash-buddy/audio/'; L=json.load(open('lines.json')); os.makedirs(R+'voices/chulbuli',exist_ok=True)
m={};jobs=[]
for k in ('hd','en'): # memes are real movie clips, never this voice
    for i,x in enumerate(L[k],1):
        n=f'voices/chulbuli/{k}-{i:02d}.mp3'; m[x]=n; jobs.append((f'raw/{k}-{i:02d}.wav',R+n))
F='silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,asetrate=24000*1.13,aresample=24000,atempo=0.97,highpass=f=120,loudnorm=I=-16:TP=-1.5,aresample=24000'
def go(j): subprocess.run(['ffmpeg','-v','error','-y','-i',j[0],'-af',F,'-ac','1','-b:a','48k',j[1]],check=True)
list(T(4).map(go,jobs))
v=json.load(open(R+'voices.json')); v['voices']=[a for a in v['voices'] if a['id']!='chulbuli']+[{'id':'chulbuli','name':'Chulbuli','about':'cute, speaks every normal line'}]; v['lines']['chulbuli']=m
s=json.dumps(v,ensure_ascii=False,indent=1); open(R+'voices.json','w').write(s+'\n')
