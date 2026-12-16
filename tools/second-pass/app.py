"""Run locally: python app.py. No hosted backend, no uploads to GitHub."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser, threading
from review import extract_pdf, review_chunk, make_chunks, RUBRIC, MAX_BYTES

HOST, PORT = "127.0.0.1", 8765
ORIGIN = f"http://{HOST}:{PORT}"
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args): pass
    def reply(self,status,body,mime="application/json"):
        content=body if isinstance(body,bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type",mime)
        self.send_header("Content-Length",str(len(content)))
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Content-Security-Policy","default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; object-src 'none'")
        self.end_headers(); self.wfile.write(content)
    def allowed(self):
        return self.headers.get("Host")==f"{HOST}:{PORT}"
    def do_GET(self):
        if not self.allowed(): return self.reply(403,{"error":"Local access only."})
        if self.path=="/": return self.reply(200,Path(__file__).with_name("index.html").read_bytes(),"text/html; charset=utf-8")
        if self.path=="/rubric": return self.reply(200,{"rubric":RUBRIC})
        self.reply(404,{"error":"Not found."})
    def do_POST(self):
        if not self.allowed() or self.headers.get("Origin")!=ORIGIN or self.headers.get("X-Second-Pass")!="1":
            return self.reply(403,{"error":"Local app requests only."})
        try:
            length=int(self.headers.get("Content-Length","0"))
            if not 0<length<=MAX_BYTES: raise ValueError("Invalid or oversized request.")
            data=self.rfile.read(length)
            if self.path=="/extract":
                pages=extract_pdf(data); return self.reply(200,{"pages":pages})
            if self.path=="/chunks":
                args=json.loads(data); return self.reply(200,{"chunks":make_chunks(args["pages"])})
            if self.path=="/review":
                args=json.loads(data)
                return self.reply(200,{"findings":review_chunk(args["pages"],args["key"],args["model"],args["context"])})
            self.reply(404,{"error":"Not found."})
        except ValueError as e: self.reply(400,{"error":str(e)})
        except Exception: self.reply(400,{"error":"Could not process this request. Check the PDF and try again."})
if __name__=="__main__":
    server=ThreadingHTTPServer((HOST,PORT),Handler)
    print(f"Second Pass is running at {ORIGIN}. Press Ctrl+C to stop.")
    threading.Timer(.7,lambda:webbrowser.open(ORIGIN)).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
