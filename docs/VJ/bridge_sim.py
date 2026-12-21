# Sk0ll0 Tek VJ 02 bridge simulator, protocol 0.1: 16 RGB tracks, running status.
# Feed it (time_ms, byte) pairs from the Electribe MIDI OUT. It keeps one DMX
# universe and follows the safety rules in the VJ 02 design:
#  power-up disarmed and dark; arming needs a fresh heartbeat, a complete frame
#  and master 0; 1 s without heartbeat latches blackout and drops pending data;
#  heartbeat recovery never rearms; CC55 127 blacks out at once.
class Bridge:
    def __init__(s):
        s.dmx=[0]*512;s.armed=False;s.black=False;s.master=0;s.stage={};s.live={}
        s.last_beat=None;s.frame_ok=False;s.run=None;s.data=[];s.now=0;s.log=[]
    def arm(s):
        ok=s.last_beat is not None and s.now-s.last_beat<1000 and s.frame_ok and s.master==0
        s.log.append((s.now,'arm' if ok else 'arm refused'))
        if ok:s.armed=True;s.black=False
        return ok
    def _cc(s,ch,k,v):
        if ch==15 and k==55 and v==127:s.black=True;s.stage={};s.log.append((s.now,'blackout'))
        elif ch==15 and k==119:s.last_beat=s.now
        elif ch==15 and k==24:s.master=v
        elif ch==15 and k==23:
            if all((t,c) in s.stage for t in (0,) for c in range(3)):s.frame_ok=True
            s.live.update(s.stage);s.stage={}
        elif 20<=k<=22:s.stage[(ch,k-20)]=v
    def feed(s,t,b):
        s.tick(t)
        if b&0x80:s.run=b;s.data=[];return
        s.data.append(b)
        if s.run is not None and s.run&0xf0==0xb0 and len(s.data)==2:
            s._cc(s.run&15,*s.data);s.data=[]
        s.out()
    def tick(s,t):
        s.now=t
        if s.armed and s.last_beat is not None and t-s.last_beat>=1000 and not s.black:
            s.black=True;s.stage={};s.log.append((t,'timeout'))
        s.out()
    def out(s):
        for t in range(16):          # track n: RGB fixture at DMX address 3n+1
            for c in range(3):
                v=s.live.get((t,c),0)
                s.dmx[3*t+c]=round(255*v*s.master/127/127) if s.armed and not s.black else 0
