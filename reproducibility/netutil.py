"""HTTP helper that distinguishes 'checked and absent' from 'could not check'.
A silent failure here would turn an unverified reference into a false negative,
so 429/5xx are surfaced as exceptions and the caller records them separately."""
import time,urllib.request,urllib.error

UA={'User-Agent':'bibliography-verification/1.0 (academic literature review)'}

class Unavailable(Exception):
    """Service refused or failed; the question was NOT answered."""

class Pacer:
    def __init__(self,gap): self.gap=gap; self.last=0.0
    def wait(self):
        dt=time.time()-self.last
        if dt<self.gap: time.sleep(self.gap-dt)
        self.last=time.time()

def fetch(url,pacer=None,timeout=60,tries=5,base=8):
    last=None
    for a in range(tries):
        if pacer: pacer.wait()
        try:
            return urllib.request.urlopen(urllib.request.Request(url,headers=UA),
                                          timeout=timeout).read().decode('utf-8','replace')
        except urllib.error.HTTPError as ex:
            last=ex
            if ex.code in (429,500,502,503,504):
                time.sleep(base*(2**a))   # 8,16,32,64,128s
                continue
            if ex.code==404: return None   # genuinely absent
            time.sleep(base*(2**a)); continue
        except Exception as ex:
            last=ex; time.sleep(base*(2**a)); continue
    raise Unavailable('%s after %d tries: %s'%(url[:90],tries,last))

def probe(url,pacer=None):
    """Return True if the service is answering at all."""
    try:
        fetch(url,pacer=pacer,tries=2,base=10); return True
    except Unavailable:
        return False
