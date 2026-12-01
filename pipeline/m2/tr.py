import sys,json,os
from faster_whisper import WhisperModel
m=WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo",device="cpu",compute_type="int8",cpu_threads=os.cpu_count() or 2)
import subprocess,numpy as np
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
aud=np.frombuffer(raw,np.float32)
segs,_=m.transcribe(aud,language="ar",word_timestamps=True,beam_size=5,vad_filter=False)
out=[]
for s in segs:
    out.append({"s":s.start,"e":s.end,"t":s.text,"w":[[w.start,w.end,w.word] for w in s.words]})
    print(round(s.start,2),round(s.end,2),s.text,flush=True)
json.dump(out,open(sys.argv[2],"w"),ensure_ascii=False)
