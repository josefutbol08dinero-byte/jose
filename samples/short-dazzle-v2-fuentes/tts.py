import json,sys,time,urllib.request,os
base=sys.argv[1]
G=json.load(open(f"{base}/guion.json"))
for s in G:
    out=f"{base}/audio/{s['id']}.mp3"
    if os.path.exists(out) and os.path.getsize(out)>1000: continue
    body=json.dumps({"text":s["text"],"reference_id":"a335d470fff248e8890dce6550a2874b","format":"mp3"}).encode()
    for a in range(6):
        req=urllib.request.Request("https://api.fish.audio/v1/tts",data=body,headers={"Authorization":"Bearer proxy-managed","Content-Type":"application/json","model":"s2.1-pro-free"})
        try:
            d=urllib.request.urlopen(req,timeout=180).read(); open(out,"wb").write(d); print(s["id"],len(d)); break
        except urllib.error.HTTPError as e:
            print(s["id"],"HTTP",e.code,e.read()[:200]); time.sleep(20)
