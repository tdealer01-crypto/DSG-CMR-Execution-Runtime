# CMR R3+R4 Agent SDK R1 — Public research edition

**Don't take our word for it. Run it. / ไม่ต้องเชื่อคำโฆษณา ให้รันและตรวจเอง**

A deterministic local computational tool for AI agents. The SDK does not increase physical compute power; it exposes the existing R3 calculation and R4 reversible simulation/verification as three local tools, with exact job IDs, repeat-result retrieval, and integrity checks.

- Original source inputs pinned; 3,499,200 fixed synthetic values per worker, 291,600 groups × 12 channels.
- Original evaluation: R4 direct 22.745 s; SDK cold 22.734 s; restart duplicate 0.139 s, zero kernel invocations; 19/19 checks.
- Independent reviewer used worker 137, scale 7: direct 22.311 s; SDK cold 25.423 s; restart duplicate 0.233 s. Entire result matched independent calculation. This is repeated-job retrieval, not compute acceleration.
- Separate NumPy checker verifies the original raw data, PNG, output and action digests and exact inverse. It is not the SDK kernel and does not perform identical detailed checks.
- **Important limitation:** a malicious writer with access to the cache can rewrite both content and checksums. No signature, no untrusted multi-tenant or Production guarantee. GPU NOT_RUN. No Spacetime, private runtime, credentials, or access grants.

## Download / ดาวน์โหลด

[Original public PNG (SDK source, tests, license and evidence)](CMR-Agent-SDK-R3R4-R1-PUBLIC.png)

SHA-256: `5839ea76bdfe7206ef4f5628594ff24c1658a70380ce8f205812bf1e381d2c1f`  
Size: 30,768 bytes. 18 recovered files, independently byte-compared. Do not re-encode or screenshot the PNG.

## Recover and test / วิธีใช้

Download the original PNG. Save the following non-executing decoder as `recover.py`. Python + Pillow is required for decoding; Node.js is required to run the SDK. Optional NumPy 2.3.5 for independent numerical verification. This decoder checks the PNG pin, payload hash and per-file manifest before extracting; never runs recovered code.


```python
"""Read only the CMR data capsule; never execute anything recovered."""
from pathlib import Path,PurePosixPath
from PIL import Image
import hashlib,io,json,struct,sys,zipfile,stat,re
from hashlib import sha256
def unpack(png,out,expected):
 data=Path(png).read_bytes()
 if sha256(data).hexdigest()!=expected:raise ValueError('outer SHA256 mismatch')
 with Image.open(io.BytesIO(data)) as im:
  if im.format!='PNG' or im.mode!='RGB' or im.width*im.height*3>4_000_000:raise ValueError('image')
  raw=im.tobytes()
 if len(raw)<48:raise ValueError('header')
 magic,n,digest=struct.unpack('>8sQ32s',raw[:48]); payload=raw[48:48+n]
 if magic!=b'DSGCMR01' or n!=len(payload) or sha256(payload).digest()!=digest or any(raw[48+n:]):raise ValueError('payload')
 with zipfile.ZipFile(io.BytesIO(payload)) as z:
  infos=z.infolist();names=z.namelist()
  if len(names)!=len(set(names)) or len(names)>100 or sum(x.file_size for x in infos)>4_000_000:raise ValueError('archive')
  for name,i in zip(names,infos):
   p=PurePosixPath(name)
   if p.is_absolute() or '..' in p.parts or '\\' in name or p.as_posix()!=name or name.endswith('/') or stat.S_ISLNK(i.external_attr>>16):raise ValueError('path')
  manifest=json.loads(z.read('cmr.package.json'));entries=manifest['entries']
  if manifest['format']!='DSGCMR01' or len(entries)!=manifest['entry_count']:raise ValueError('manifest')
  pins={e['path']:(e['sha256'],e['bytes']) for e in entries}
  if len(pins)!=len(entries) or set(names)!=set(pins)|{'cmr.package.json'}:raise ValueError('coverage')
  for name,(h,size) in pins.items():
   b=z.read(name)
   if not re.fullmatch('[0-9a-f]{64}',h) or len(b)!=size or sha256(b).hexdigest()!=h:raise ValueError('file pin')
  dest=Path(out);dest.mkdir(exist_ok=False)
  for name in names:
   p=dest/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(name))
  print(f'PASS: {len(pins)} files independently verified and recovered; execution NOT_RUN')
if __name__=='__main__':
 if len(sys.argv)!=4:raise SystemExit('usage: python recover-public-sdk.py input.png fresh-output-dir expected-sha256')
 unpack(*sys.argv[1:])
```

```sh
python recover.py CMR-Agent-SDK-R3R4-R1-PUBLIC.png cmr-sdk 5839ea76bdfe7206ef4f5628594ff24c1658a70380ce8f205812bf1e381d2c1f
cd cmr-sdk
node cli.cjs specs
node cli.cjs run r4 137 7
node cli.cjs run r4 137 7
python verify_independent.py --worker 137 --scale 7
```

The first R4 command actually computes; the second reuses the exact saved receipt. Check `INDEPENDENT-REVIEW.md`, `benchmark-evidence.json`, and `independent-verifier-evidence.json`. Run `python experiment.py` in a fresh extracted folder to reproduce baseline comparisons. The SDK exposes a minimal local stdio JSON-RPC endpoint; a particular Agent host's native connector support is not certified.

**License / สิทธิใช้งาน:** Free personal, educational, noncommercial research use; commercial use requires prior written authorization. The exact notice is inside the recovered LICENSE.txt. This is CMR, separate from DSG ONE and any token.
