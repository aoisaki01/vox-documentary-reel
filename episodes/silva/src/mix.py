import soundfile as sf,numpy as np, subprocess as sp
from voice import lines
from pathlib import Path
from scipy.signal import resample_poly
import json
cuts=[0,114,240,400,511,677,861,921,1094,1244,1440]
a=np.zeros(48000*48)
for i,j in enumerate(cuts[:-1]):
 x,s=sf.read(f'qa/n{i}.mp3')
 y=np.where(abs(x)>.004)[0];x=x[max(0,y[0]-int(.071*s)):y[-1]+int(.104*s)]
 x=resample_poly(x,48000,s);x=x/np.max(abs(x))*.83
 st=(j+2)*1600
 assert len(x)+st<cuts[i+1]*1600,(i,len(x))
 a[st:st+len(x)]=x
sf.write('assets/voice.wav',a,48000)
sp.run(['ffmpeg','-v','error','-y','-i','assets/voice.wav','-i','assets/score.wav','-filter_complex','[0:a]highpass=f=75,acompressor=threshold=0.09:ratio=2.5:attack=8:release=150:makeup=2,asplit=2[d][v];[1:a]volume=0.49,equalizer=f=2000:t=q:w=1:g=-4,afade=out:st=46:d=2[b];[b][d]sidechaincompress=threshold=.035:ratio=4:attack=12:release=320[m];[v][m]amix=inputs=2:normalize=0,alimiter=limit=.87:latency=1,apad=whole_dur=48','-t','48','-ar','48000','-ac','2','assets/Recut.wav'],check=True)
Path('src/cuts.json').write_text(json.dumps(cuts))
