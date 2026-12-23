import espeakng_loader as _l
from phonemizer.backend.espeak.wrapper import EspeakWrapper as _W
_W.set_library(_l.get_library_path()); _W.set_data_path(_l.get_data_path())
import numpy as np, onnxruntime as ort
from misaki import espeak
D='/home/user/tts/k/kokoro-multi-lang-v1_0/'
g2p={'hi':espeak.EspeakG2P(language='hi'),'en':espeak.EspeakG2P(language='en-us')}
tok={}
for l in open(D+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n'); k,v=l.rsplit(' ',1); tok[k if k else ' ']=int(v)
V=np.fromfile(D+'voices.bin','float32').reshape(-1,510,1,256)
so=ort.SessionOptions(); so.intra_op_num_threads=3
S=ort.InferenceSession(D+'model.onnx',so)
def say(text,sid,speed=1.0,lang='hi'):
    ph=g2p[lang](text); ph=ph if isinstance(ph,str) else ph[0]; miss={c for c in ph if c not in tok}
    ids=[tok[c] for c in ph if c in tok]
    a=S.run(None,{'tokens':np.array([[0,*ids,0]],'int64'),'style':V[sid][len(ids)-1],'speed':np.array([speed],'float32')})[0].reshape(-1)
    return a,ph,miss
