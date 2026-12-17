import base64
open("index.html","w",encoding="utf-8",newline="\n").write(open("src.html",encoding="utf-8").read().replace("__FONT__",base64.b64encode(open("baloo.woff2","rb").read()).decode()))
