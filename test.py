# Plays fast games with weak, average and strong robot players and prints how many kites each cuts (needs Chrome)
import subprocess,re,os
import tempfile; S=tempfile.mkdtemp().replace("\\","/"); t=open("index.html",encoding="utf-8").read()
t=t.replace("if(Q.has('bot')){me.skill=.93;","if(window.BOT){me.skill=window.BOT;").replace("setTimeout(()=>{if(mode!=='play')return;if(lives>0)","window.later=1.5;window.again=(()=>{if(mode!=='play')return;if(lives>0)").replace("else end()},1500)}","else end()})}")
t=t.replace("hold=me.hold}me.hold=hold;","/*PLAYER*/if(me.heat)me.hold=Math.random()<.3+.7*window.BOT;hold=me.hold}me.hold=hold;")
t=t.replace("</body>","""<script>addEventListener('load',()=>setTimeout(()=>{const o=[];for(const b of [.3,.6,.93]){window.BOT=b;const r=[];for(let n=0;n<14;n++){reset();mode='play';window.later=0;let i=0;for(;i<90*200&&mode==='play';i++){step(1/90);if(window.later>0&&(window.later-=1/90)<=0)window.again()}r.push([score,i/90])}r.sort((a,b)=>a[0]-b[0]);o.push('skill '+b+': kites median '+r[7][0]+' (low '+r[1][0]+', high '+r[12][0]+'), seconds median '+[...r].sort((a,b)=>a[1]-b[1])[7][1].toFixed(0))}console.log('BAL '+o.join(' | '))},500))</script></body>""")
open(S+"/kt.html","w",encoding="utf-8").write(t)
import time
p=subprocess.Popen(["C:/Program Files/Google/Chrome/Application/chrome.exe","--headless=new","--no-first-run","--user-data-dir="+S+"/kp3","--window-size=540,960","--remote-debugging-port=0","--enable-logging=stderr","file:///"+S+"/kt.html?mute=1"],stderr=open(S+"/kt.log","w"),stdout=subprocess.DEVNULL)
for i in range(150):
    time.sleep(1); r=open(S+"/kt.log",errors="ignore").read()
    if "BAL" in r: break
p.terminate(); m=re.findall(r'BAL [^"]*',r); print(m[0].replace(" | ","\n") if m else r[-600:])
