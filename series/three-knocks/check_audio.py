"""Transcribes the voice track of one episode and prints any line whose words were not heard as written."""
import sys,json,re,difflib,soundfile as sf,sherpa_onnx as s
n=sys.argv[1];d="../../.models/sherpa-onnx-whisper-base.en/base.en-"
r=s.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",num_threads=1)
x,sr=sf.read(f".work/voice{n}.wav",dtype="float32");N=lambda t:re.sub(r"[^a-z0-9 ]","",t.lower()).split()
for q in json.load(open(f".work/ep{n}.json"))["shots"]:
    for l in q["lines"]:
        a=q["start"]+l["a"];b=q["start"]+l["b"];z=r.create_stream();z.accept_waveform(sr,x[int(a*sr):int(b*sr)]);r.decode_stream(z)
        m=difflib.SequenceMatcher(None,N(l["en"]),N(z.result.text)).ratio()
        if m<.9:print(f"ep{n} {m:.2f} {l['who']}: {l['en']}  ->  {z.result.text}")
print("ep",n,"checked")
