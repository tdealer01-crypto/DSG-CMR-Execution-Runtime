"""Standalone local runtime; no owner service or credentials required."""
import argparse, hashlib, json, sqlite3, sys, uuid, subprocess, pathlib
from html.parser import HTMLParser

def canon(x): return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
def sha(x): return hashlib.sha256(canon(x).encode()).hexdigest()
class Title(HTMLParser):
 def __init__(self): super().__init__(); self.active=False; self.parts=[]
 def handle_starttag(self,t,a):
  if t=='title': self.active=True
 def handle_endtag(self,t):
  if t=='title': self.active=False
 def handle_data(self,d):
  if self.active: self.parts.append(d)
def execute(op):
 if op=='health':
  r=subprocess.run([sys.executable,'--version'],capture_output=True,text=True,timeout=10,check=True)
  return {'python':r.stdout.strip()}
 if op=='read-example':
  import urllib.request
  class NoRedirect(urllib.request.HTTPRedirectHandler):
   def redirect_request(self,*a,**k): return None
  opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect())
  with opener.open('https://example.com/',timeout=10) as r:
   data=r.read(262145)
   if len(data)>262144: raise ValueError('SIZE_LIMIT')
   p=Title(); p.feed(data.decode('utf-8','replace'))
   return {'http':r.status,'title':''.join(p.parts),'body_sha256':hashlib.sha256(data).hexdigest()}
 raise ValueError('OP_DENIED')
def run(root,key,op,approved=False):
 if op not in ('health','read-example') or not key or len(key)>100: raise ValueError('INVALID_PLAN')
 if op=='read-example' and not approved: return {'state':'BLOCK','reason':'NETWORK_APPROVAL_REQUIRED'}
 root=pathlib.Path(root); root.mkdir(parents=True,exist_ok=True)
 db=sqlite3.connect(root/'byby.sqlite',timeout=10)
 try:
  db.execute('CREATE TABLE IF NOT EXISTS jobs (k TEXT PRIMARY KEY, op TEXT, id TEXT, result TEXT, digest TEXT)'); db.commit()
  db.execute('BEGIN IMMEDIATE'); row=db.execute('SELECT op,id,result,digest FROM jobs WHERE k=?',(key,)).fetchone()
  if row:
   if row[0]!=op: raise ValueError('KEY_CONFLICT')
   if row[2] is None: return {'state':'BLOCK','job_id':row[1],'reason':'INCOMPLETE_NO_AUTORETRY'}
   obj=json.loads(row[2])
   if sha(obj)!=row[3] or obj['job_id']!=row[1] or obj['operation']!=op: raise ValueError('EVIDENCE_MISMATCH')
   return obj
  jid=str(uuid.uuid4()); db.execute('INSERT INTO jobs VALUES (?,?,?,NULL,NULL)',(key,op,jid)); db.commit()
  try: obj={'state':'PASS','job_id':jid,'operation':op,'result':execute(op)}
  except Exception as e: obj={'state':'FAIL','job_id':jid,'operation':op,'error':type(e).__name__}
  with db: db.execute('UPDATE jobs SET result=?,digest=? WHERE k=?',(canon(obj),sha(obj),key))
  return obj
 finally: db.close()
if __name__=='__main__':
 p=argparse.ArgumentParser(); p.add_argument('workspace'); p.add_argument('key'); p.add_argument('operation',choices=['health','read-example']); p.add_argument('--approve-network',action='store_true'); a=p.parse_args(); print(canon(run(a.workspace,a.key,a.operation,a.approve_network)))
