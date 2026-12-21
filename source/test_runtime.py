import unittest,tempfile,subprocess,sys,json,pathlib,sqlite3
from runtime import run
class Tests(unittest.TestCase):
 def test_restart(self):
  with tempfile.TemporaryDirectory() as d:
   cmd=[sys.executable,str(pathlib.Path(__file__).with_name('runtime.py')),d,'key','health']; a=json.loads(subprocess.check_output(cmd)); b=json.loads(subprocess.check_output(cmd)); self.assertEqual(a,b); self.assertEqual(a['state'],'PASS')
 def test_gate(self):
  with tempfile.TemporaryDirectory() as d: self.assertEqual(run(d,'x','read-example')['state'],'BLOCK')
 def test_denied(self):
  with tempfile.TemporaryDirectory() as d:
   with self.assertRaises(ValueError): run(d,'x','arbitrary-shell')
 def test_tamper(self):
  with tempfile.TemporaryDirectory() as d:
   run(d,'x','health'); db=sqlite3.connect(pathlib.Path(d)/'byby.sqlite'); db.execute("update jobs set digest='bad'"); db.commit(); db.close()
   with self.assertRaises(ValueError): run(d,'x','health')
if __name__=='__main__': unittest.main()
