import gzip, struct

class R:
    def __init__(s,b): s.b=b; s.i=0
    def u1(s):
        v=s.b[s.i]; s.i+=1; return v
    def i1(s):
        v=struct.unpack_from('>b',s.b,s.i)[0]; s.i+=1; return v
    def i2(s):
        v=struct.unpack_from('>h',s.b,s.i)[0]; s.i+=2; return v
    def i4(s):
        v=struct.unpack_from('>i',s.b,s.i)[0]; s.i+=4; return v
    def i8(s):
        v=struct.unpack_from('>q',s.b,s.i)[0]; s.i+=8; return v
    def f4(s):
        v=struct.unpack_from('>f',s.b,s.i)[0]; s.i+=4; return v
    def f8(s):
        v=struct.unpack_from('>d',s.b,s.i)[0]; s.i+=8; return v
    def st(s):
        n=struct.unpack_from('>H',s.b,s.i)[0]; s.i+=2
        v=s.b[s.i:s.i+n].decode('utf-8',errors='replace'); s.i+=n; return v
    def payload(s,t):
        if t==1: return s.i1()
        if t==2: return s.i2()
        if t==3: return s.i4()
        if t==4: return s.i8()
        if t==5: return s.f4()
        if t==6: return s.f8()
        if t==7:
            n=s.i4(); v=s.b[s.i:s.i+n]; s.i+=n; return list(v)
        if t==8: return s.st()
        if t==9:
            et=s.u1(); n=s.i4()
            return [s.payload(et) for _ in range(n)]
        if t==10:
            d={}
            while True:
                tt=s.u1()
                if tt==0: break
                nm=s.st(); d[nm]=s.payload(tt)
            return d
        if t==11:
            n=s.i4(); v=struct.unpack_from('>%di'%n,s.b,s.i); s.i+=4*n; return list(v)
        if t==12:
            n=s.i4(); v=struct.unpack_from('>%dq'%n,s.b,s.i); s.i+=8*n; return list(v)
        raise ValueError('tag '+str(t))

def load(path):
    raw=open(path,'rb').read()
    try: raw=gzip.decompress(raw)
    except Exception: pass
    r=R(raw); t=r.u1(); assert t==10; r.st()
    return r.payload(10)
