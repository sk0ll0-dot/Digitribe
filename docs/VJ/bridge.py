"""Sk0ll0 Tek VJ. Local Art-Net 4 sender, single RGB universe."""
import argparse,ipaddress,socket,struct,time,threading,webbrowser
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
URL='http://127.0.0.1:8765'
zero=bytes(512)
current=zero
stamp=0
def packet(frame,u,seq):
    return b'Art-Net\0\x00\x50\x00\x0e'+bytes([seq,0])+struct.pack('<H',u)+b'\x02\x00'+frame
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        if self.path!='/' or self.headers.get('Host')!=URL[7:]:return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(Path(__file__).with_name('VJ.html').read_bytes())
    def do_POST(self):
        global stamp,current
        if self.headers.get('Origin')!=URL or self.path!='/dmx' or self.headers.get('Content-Length')!='512':
            return self.send_error(403)
        frame=self.rfile.read(512)
        if len(frame)!=512:return self.send_error(400)
        current=frame
        stamp=time.monotonic()
        self.send_response(204)
        self.end_headers()
def output(addr,u,stop):
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as sock:
        seq=1
        while True:
            frame=current if not stop.is_set() and time.monotonic()-stamp<0.7 else zero
            try:sock.sendto(packet(frame,u,seq),(addr,6454))
            except OSError as exc:print(exc)
            seq=seq%255+1
            if stop.is_set() and frame==zero:break
            stop.wait(.04)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('node',type=ipaddress.IPv4Address)
    p.add_argument('universe',type=int,nargs='?',default=0)
    args=p.parse_args()
    if not 0<=args.universe<=32767 or args.node.is_multicast or args.node.is_unspecified:p.error('Check node and universe')
    server=HTTPServer(('127.0.0.1',8765),Handler)
    stop=threading.Event()
    t=threading.Thread(target=output,args=(str(args.node),args.universe,stop))
    t.start()
    try:
        print(URL,'->',args.node,args.universe)
        webbrowser.open(URL)
        server.serve_forever()
    except KeyboardInterrupt:pass
    finally:
        stop.set();t.join();server.server_close()
