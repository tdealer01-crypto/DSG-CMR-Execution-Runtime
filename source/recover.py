import sys,hashlib,struct,pathlib
from PIL import Image
im=Image.open(sys.argv[1]); assert im.format=='PNG' and im.mode=='RGB'
b=im.tobytes(); n=struct.unpack('>Q',b[8:16])[0]; p=b[48:48+n]
if b[:8]!=b'DSGCMR01' or not 0<n<=2000000 or len(p)!=n or hashlib.sha256(p).digest()!=b[16:48]: raise ValueError('INVALID_PAYLOAD')
with pathlib.Path(sys.argv[2]).open('xb') as f: f.write(p)
