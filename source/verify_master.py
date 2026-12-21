import hashlib,json,sys,zipfile,io
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

def verify(payload, signature, trusted_key):
    try:
        Ed25519PublicKey.from_public_bytes(trusted_key).verify(signature,b"CMR-MASTER-v1\x00"+payload)
        return "OFFICIAL"
    except Exception:
        return "MODIFIED_OR_UNTRUSTED"

def inspect_png(path, trusted_key):
    from PIL import Image
    import struct
    with Image.open(path) as im:
        if im.format != "PNG" or im.mode != "RGB": raise ValueError("FORMAT")
        b=im.tobytes()
    if b[:8]!=b"DSGCMR01": raise ValueError("MAGIC")
    n=struct.unpack(">Q",b[8:16])[0]
    if not 0<n<=2000000 or len(b)<48+n+64: raise ValueError("LENGTH")
    payload=b[48:48+n]
    if hashlib.sha256(payload).digest()!=b[16:48]: raise ValueError("HASH")
    return verify(payload,b[48+n:48+n+64],trusted_key),payload

if __name__=="__main__":
    print(inspect_png(sys.argv[1],Path(sys.argv[2]).read_bytes())[0])
