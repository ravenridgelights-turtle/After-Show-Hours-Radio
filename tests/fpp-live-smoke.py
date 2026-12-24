"""Exercise the real FPP public HTTP API, command registration and native media callback."""
import json, os, time, urllib.request, urllib.error
from pathlib import Path
if os.environ.get('SHELLWAVE_CI') != '1' or not Path('/.dockerenv').exists():
    raise SystemExit('Disposable FPP CI container only.')
BASE='http://127.0.0.1'
API='/api/plugin/After-Show-Hours-Radio/'
def request(path, data=None):
    body=None if data is None else json.dumps(data).encode()
    with urllib.request.urlopen(urllib.request.Request(BASE+path,data=body,headers={'Content-Type':'application/json'}),timeout=8) as res:
        raw=res.read()
        try: return json.loads(raw)
        except ValueError: return raw.decode()
def plugin(path, data=None):
    r=request(API+path,data)
    assert r['status'] is True,r
    return r['data']
def until(label,fn,timeout=30):
    end=time.monotonic()+timeout;last=None
    while time.monotonic()<end:
        try:
            last=fn()
            if last:
                print('PASS:',label,flush=True)
                return last
        except (OSError,ValueError,AssertionError,KeyError) as exc:
            last=repr(exc)
        time.sleep(.25)
    raise AssertionError(f'{label}: {last!r}')
def state(): return plugin('details')
def playing():
    d=state(); return d['state']['wanted'] and d['audio']['player']['state']=='play'
def stopped():
    d=state();return not d['state']['wanted'] and d['audio']['player']['state']=='stop'
def command(name,args=[]):
    return request('/api/command',{'command':name,'args':args})
def status(): return request('/api/system/status')
def main():
    until('FPP public status available and idle',lambda: status()['status_name'].lower()=='idle' and int(status()['status'])==0,60)
    until('Legacy plugin endpoint registered and real MPD available',lambda: state()['audio']['player']['state']=='stop')
    a=plugin('station',{'name':'CI silent stream','url':'http://127.0.0.1:19087/shellwave-ci.wav','volume':41})
    plugin('preset',{'slot':1,'uid':a['uid'],'bank':'christmas'})
    plugin('control',{'action':'play','uid':a['uid']})
    until('Manual radio play uses public FPP status and real MPD',playing)
    # Verify previously stored playlist command names remain usable.
    command('After Show Hours Radio - Stop')
    until('Original Stop command remains registered',stopped)
    command('ShellWave Radio - Play Preset',['1','Christmas'])
    until('New ShellWave preset alias runs the real MPD',playing)
    request('/api/sequence/shellwave-ci.fseq/start/0',{})
    until('FPP runs an actual silent sequence',lambda: status().get('current_sequence')=='shellwave-ci.fseq')
    assert playing()
    # Manual tuning must still be available during a lights-only sequence.
    plugin('control',{'action':'play','uid':a['uid']})
    until('Radio and confirmed silent sequence coexist',playing)
    until('Silent sequence completes without radio Stop',lambda: int(status()['status'])==0,30)
    assert playing()
    request('/api/playlist/ShellWave-CI/start',{})
    until('Native FPP media callback stopped MPD and cleared wanted state',stopped,15)
    print('PASS: real FPP commands, public API, silent sequence and automatic media handoff',flush=True)
if __name__=='__main__':main()
