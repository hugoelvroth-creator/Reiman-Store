# Downloads the newest Reiman PRO update from the Reiman Store into Downloads.
# Run in Terminal:  curl -sL https://raw.githubusercontent.com/hugoelvroth-creator/reiman-store/main/get-update.py | python3
import base64, hashlib, json, os, re, time, urllib.request

BASE = 'https://raw.githubusercontent.com/hugoelvroth-creator/reiman-store/main/'

def get(url):
    url = url if url.startswith('http') else BASE + url.lstrip('./')
    req = urllib.request.Request(url + ('&' if '?' in url else '?') + 'nocache=%d' % time.time(), headers={'Cache-Control': 'no-cache'})
    return urllib.request.urlopen(req, timeout=60).read()

num = lambda v: int((re.search(r'r(\d+)', v or '') or [0, 0])[1])
catalog = json.loads(get('catalog.json'))
updates = sorted(catalog.get('updates', []), key=lambda u: num(u['version']))
if not updates:
    raise SystemExit('There are no updates in the Reiman Store yet.')
u = updates[-1]
try:
    current = open('/etc/reiman/version').read().strip()
except OSError:
    current = 'unknown'
print('Installed: %s   Newest in the Store: %s' % (current, u['version']))
parts = u.get('parts') or [u['url']]
data = b''
for i, p in enumerate(parts, 1):
    print('Downloading part %d of %d...' % (i, len(parts)))
    data += get(p)
if u.get('encoding') == 'base64':
    data = base64.b64decode(re.sub(rb'\s+', b'', data))
if hashlib.sha256(data).hexdigest() != u['sha256'].lower():
    raise SystemExit('The download was damaged. Run the command again.')
dest = os.path.expanduser('~/Downloads/reiman-update-%s.sh' % u['version'])
os.makedirs(os.path.dirname(dest), exist_ok=True)
with open(dest, 'wb') as f:
    f.write(data)
print('Saved to Downloads. Open Reiman Store > System updates, tap Check for updates, then Install.')
