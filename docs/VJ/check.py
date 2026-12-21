import bridge,socket,threading,time
from playwright.sync_api import sync_playwright
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);s.bind(('127.0.0.1',6454));s.settimeout(2)
srv=bridge.HTTPServer(('127.0.0.1',8765),bridge.Handler)
threading.Thread(target=srv.serve_forever,daemon=True).start()
stop=threading.Event()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream'])
 p=b.new_page();p.on('pageerror',lambda e: print(e));p.goto(bridge.URL);p.click('#mic');p.wait_for_timeout(500)
 print(p.inner_text('#status'));assert p.evaluate('an!=null')
 p.evaluate('window.tone=ctx.createOscillator();tone.frequency.value=95;tone.connect(an);tone.start()');p.wait_for_timeout(500);assert p.evaluate('bands[0]>0');print('PASS bass response')
 p.evaluate('midi([191,20,127]);midi([191,49,127])');assert p.evaluate('v[0]==127&&mode==1')
 p.click('#save');p.click('#load');p.evaluate('pad(14)');p.click('#arm');p.wait_for_timeout(250)
 assert any(bridge.current)
 threading.Thread(target=bridge.output,args=('127.0.0.1',5,stop),daemon=True).start()
 data=s.recv(600);assert len(data)==530 and data[14:18]==bytes([5,0,2,0]) and any(data[18:54]) and not any(data[54:])
 p.evaluate('midi([191,55,127])');p.wait_for_timeout(200);assert not any(bridge.current)
 p.evaluate('pad(14)');p.click('#arm');p.wait_for_timeout(250);assert any(bridge.current)
 b.close();time.sleep(1)
 s.settimeout(.1)
 try:
  while True:
   data=s.recv(600)
   if not any(data[18:]):break
 except socket.timeout:pass
 assert not any(data[18:])
 stop.set();print('PASS audio, MIDI, scene storage, ArtDMX, blackout and timeout')
