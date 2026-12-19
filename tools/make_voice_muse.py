#!/usr/bin/env python3
"""Voice thuyết minh bài 1 bằng giọng nam 1 ấm áp của Muse, ngôn ngữ vi."""
import concurrent.futures, json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
SONG=ROOT/"songs/ai-jiangshan-geng-ai-meiren"
VOICE="avocado_v2:vd_c8_zh_cn_41f6a4480d3f"
OUT=SONG/"voice-muse"; OUT.mkdir(exist_ok=True)
def one(n):
    name=f"cau-{n['line']:02d}-canh-{n['scene']:02d}.mp3"; out=OUT/name
    if out.exists() and out.stat().st_size>10000: return name+" skip"
    r=subprocess.run(["/opt/hatch/bin/tts","speak","--voice",VOICE,"--language","vi",
                      "--output",str(out),"--text-stdin"],input=n["text"],
                     capture_output=True,text=True,timeout=300)
    if r.returncode!=0: raise RuntimeError(name+" "+r.stderr[-300:])
    tmp=out.with_suffix(".tmp.mp3")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(out),
                    "-codec:a","libmp3lame","-b:a","64k",str(tmp)],check=True)
    tmp.replace(out); return name+" ok"
narration=json.loads((SONG/"narration.json").read_text(encoding="utf-8"))
done=fail=0
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    for fut in concurrent.futures.as_completed([ex.submit(one,n) for n in narration]):
        try: print(fut.result(),flush=True); done+=1
        except Exception as e: print("FAIL",e,flush=True); fail+=1
print("DONE",done,"fail",fail)
