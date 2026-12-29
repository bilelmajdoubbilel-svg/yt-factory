import subprocess,sys,json,re,numpy as np; sys.path.insert(0,'/home/user/yt-factory/pipeline')
from faster_whisper import WhisperModel

au=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],stdout=subprocess.PIPE).stdout,dtype=np.float32)
m=WhisperModel('/tmp/rv/models/whisper-small-en',device='cpu',compute_type='int8',cpu_threads=1); txt=' '.join(s.text for s in m.transcribe(au,beam_size=5)[0]); print(txt)
