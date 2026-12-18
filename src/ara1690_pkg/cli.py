
import json,sys
from http.server import BaseHTTPRequestHandler,HTTPServer
from .core import analyze,DEMO,grafico_svg
from .web import PAGE
def serve():
    class H(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def send_body(self,code,ctype,body):
            b=body.encode();self.send_response(code);self.send_header("Content-Type",ctype);self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
        def do_GET(self):
            if self.path=="/": self.send_body(200,"text/html; charset=utf-8",PAGE)
            elif self.path=="/api/health": self.send_body(200,"application/json",json.dumps({"ok":True,"agente":"ara1690","porta":16900}))
            elif self.path=="/api/demo": self.send_body(200,"application/json",json.dumps({"input":DEMO,"result":analyze(DEMO)}))
            else: self.send_body(404,"application/json",'{"error":"not found"}')
        def do_POST(self):
            if self.path!="/api/analyze": return self.send_body(404,"application/json",'{"error":"not found"}')
            try:
                data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))))
                self.send_body(200,"application/json",json.dumps(analyze(data)))
            except Exception as e: self.send_body(400,"application/json",json.dumps({"error":str(e)}))
    print("ara1690 http://127.0.0.1:16900"); HTTPServer(("127.0.0.1",16900),H).serve_forever()
def main(argv=None):
    a=list(sys.argv[1:] if argv is None else argv)
    if not a: print("usage: ara1690 demo|analyze <file.json>|grafico [path]|serve|--version"); return 0
    cmd=a[0]
    if cmd in ("--version","version"): print("ara1690 1.0.0")
    elif cmd=="demo": print(json.dumps(analyze(DEMO),indent=2,ensure_ascii=False))
    elif cmd=="analyze": print(json.dumps(analyze(json.load(open(a[1]))),indent=2,ensure_ascii=False))
    elif cmd=="grafico":
        svg=grafico_svg()
        if len(a)>1: open(a[1],"w").write(svg)
        else: sys.stdout.write(svg)
    elif cmd=="serve": serve()
    else: print("unknown command",file=sys.stderr); return 2
    return 0
