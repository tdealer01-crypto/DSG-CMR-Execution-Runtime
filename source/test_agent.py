import unittest,tempfile
from agent import agent
class AgentTests(unittest.TestCase):
 def test_goal(self):
  with tempfile.TemporaryDirectory() as d:
   a=agent(d,'one','check runtime'); self.assertEqual(a['state'],'PASS'); self.assertEqual(a,agent(d,'one','check runtime'))
 def test_unknown(self):
  self.assertEqual(agent('unused','one','unknown')['state'],'BLOCK')
 def test_network_gate(self):
  self.assertEqual(agent('unused','one','read example website')['state'],'BLOCK')
