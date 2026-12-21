"""Goal router. Explicit supported goals only; no LLM or arbitrary commands."""
import argparse,json
from runtime import run
GOALS={'check runtime':'health','read example website':'read-example'}
def agent(workspace,key,goal,approve=False):
    op=GOALS.get(goal.strip().lower())
    if op is None: return {'state':'BLOCK','reason':'UNSUPPORTED_GOAL'}
    return run(workspace,key,op,approve)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('workspace'); p.add_argument('key'); p.add_argument('goal'); p.add_argument('--approve-network',action='store_true'); a=p.parse_args(); print(json.dumps(agent(a.workspace,a.key,a.goal,a.approve_network)))
