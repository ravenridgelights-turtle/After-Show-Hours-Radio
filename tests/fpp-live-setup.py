"""CI-only fixture for real FPP and MPD. No internet radio or show files."""
import json, os, shutil, struct, wave
from pathlib import Path

if os.environ.get('SHELLWAVE_CI') != '1' or not Path('/.dockerenv').exists():
    raise SystemExit('Disposable FPP CI container only.')
media=Path('/home/fpp/media')
plugin=media/'plugins/After-Show-Hours-Radio'
for path in ('config','sequences','music','playlists','logs','plugindata/After-Show-Hours-Radio','plugins'):
    (media/path).mkdir(parents=True, exist_ok=True)
shutil.copytree('/shellwave',plugin,ignore=shutil.ignore_patterns('.git'),dirs_exist_ok=True)
(data:=media/'plugindata/After-Show-Hours-Radio').mkdir(exist_ok=True)
for folder in ('music','playlists'):
    (data/folder).mkdir(exist_ok=True)
# Silent fixtures, not copyrighted music. Real FPP and real MPD read these files.
with wave.open(str(media/'music/shellwave-ci.wav'),'wb') as f:
    f.setparams((1,2,22050,0,'NONE','not compressed'))
    f.writeframes(bytes(2*22050*12))
channels=24
header=struct.pack('<4sHBBHIIBBHHBBH',b'PSEQ',28,0,1,28,channels,240,50,0,0,0,1,2,0)
(media/'sequences/shellwave-ci.fseq').write_bytes(header+bytes(channels*240))
(media/'playlists/ShellWave-CI.json').write_text(json.dumps({
 'name':'ShellWave-CI','version':4,'leadIn':[],'leadOut':[],
 'mainPlaylist':[{'type':'media','mediaFilename':'shellwave-ci.wav','enabled':1,'playOnce':0}]
}))
# Start a real MPD with its production Unix socket, software mixer, no real audio output.
# Hardware PipeWire routing is deliberately NOT represented as tested by this fixture.
cfg=f'''music_directory "{data}/music"
playlist_directory "{data}/playlists"
db_file "{data}/mpd.db"
log_file "{media}/logs/plugin-After-Show-Hours-Radio.log"
pid_file "/run/after-show-hours-radio/mpd.pid"
bind_to_address "/run/after-show-hours-radio/mpd.sock"
auto_update "no"
zeroconf_enabled "no"
audio_output {{
 type "null"
 name "CI silent output"
 mixer_type "software"
}}
'''
Path('/tmp/shellwave-ci-mpd.conf').write_text(cfg)
