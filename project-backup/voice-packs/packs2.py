import sys; sys.path.insert(0,'/home/user/work/scripts')
from hindi_set import NEW
import texts as T
D=lambda *ks: [d for k in ks for d,_ in NEW[k]]
MOOD_EN=['Oh, this one slaps.','Cool shades, cooler beat.','Stars in my eyes.','Feel that low end.','Winking at the bass.','Look at those levels!','Ooh, music!','Yawn... so sleepy.','Ooh, where are we going?','Phew. Still in one piece.','Everything is spinning...','Whoa, bump!','Waiting for the road.']
PACKS={
 'hdnew-core': D('start','accel','brake','turn','bump'),
 'hdnew-mood': D('vibe','happy','sleepy','curious','relieved','dizzy'),
 'hdnew-swear': D('swear-turn','swear-brake','swear-accel'),
 'hdnew-sass': D('sass'),
 'swear-hd': T.SW_HD, 'sass-hd': T.SA_HD, 'swear-en': T.SW_EN, 'sass-en': T.SA_EN, 'mood-en': MOOD_EN,
}
if __name__=='__main__':
    for k,v in PACKS.items(): print('=== '+k, len(v)); print(' ... '.join(v))
