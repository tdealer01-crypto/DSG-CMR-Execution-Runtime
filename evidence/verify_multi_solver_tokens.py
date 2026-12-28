#!/usr/bin/env python3
"""Verify public CMR benchmark without private data. Local files only.
Requires Python 3.12, Pillow, tiktoken==0.12.0, Node 24, libz3 4.13.3.0.
Run with --execute only after reviewing the pinned public capsule source.
Without --execute: verify recorded payloads, source/manifest integrity and SMT2 input.
"""
import argparse, hashlib, io, json, pathlib, struct, subprocess, tempfile, zipfile
from PIL import Image
import tiktoken

def canon(value): return json.dumps(value,ensure_ascii=False,separators=(",",":"),sort_keys=True).encode()
def sha(value): return hashlib.sha256(value).hexdigest()
def count(value): return len(enc.encode(value.decode()))
def check(condition,message):
    if not condition: raise ValueError(message)

parser=argparse.ArgumentParser()
parser.add_argument("evidence",type=pathlib.Path)
parser.add_argument("catalog",type=pathlib.Path)
parser.add_argument("--execute",action="store_true",help="execute reviewed original public source")
args=parser.parse_args()
report=json.loads(args.evidence.read_text())
check(tiktoken.__version__==report["tiktoken_version"],"Tokenizer version differs")
enc=tiktoken.get_encoding(report["token_encoding"])
runner="import {registerHooks} from 'node:module';\nimport fs from 'node:fs';\nimport assert from 'node:assert/strict';\nimport {pathToFileURL} from 'node:url';\nimport {resolve} from 'node:path';\nconst [dir,kind,shardsText]=process.argv.slice(2), count=Number(shardsText);\nconst src=pathToFileURL(resolve(dir,'solver.ts')).href;\nregisterHooks({resolve(spec,context,next){if(context.parentURL===src&&spec==='./stable.js')return next('./stable.ts',context);return next(spec,context)}});\nconst {solveAimoShard}=await import(src);\nconst {sha256Stable}=await import(pathToFileURL(resolve(dir,'stable.ts')).href);\nconst modes=kind==='aimo'?['qubo','ising']:[kind]; const output=[];\nfor(const name of modes){\n const golden=JSON.parse(fs.readFileSync(resolve(dir,name+'-min.json'),'utf8')).payload;\n const problem=golden.problem, problemHash=sha256Stable({schemaVersion:'dsg-aimo-v1',problem});\n const got=[];\n for(let i=0;i<count;i++){\n  const req={schemaVersion:'dsg-aimo-v1',problem,problemHash,shard:{index:i,shardCount:count,shardId:'qa-shard-'+i,seed:'qa-seed',problemHash},maxCandidates:2,maxAssignments:8,strategyHint:null};\n  const result=solveAimoShard(req); assert.equal(result.status,'PASS');assert.equal(result.searchComplete,true);assert.equal(result.wholeSpaceSearched,count===1);assert.equal(result.searchedAssignments,8/count);\n  for(let n=0;n<10;n++) assert.deepEqual(solveAimoShard(req),result);\n  got.push(result);\n }\n const best=got.flatMap(r=>r.candidates).sort((a,b)=>Number(BigInt(a.witness.energy)-BigInt(b.witness.energy))||Number(BigInt(a.witness.assignmentIndex)-BigInt(b.witness.assignmentIndex)))[0].witness;\n assert.equal(best.energy,golden.witness.energy);assert.equal(best.assignmentIndex,golden.witness.assignmentIndex);\n output.push(...got);\n}\nconsole.log(JSON.stringify({results:output}));"
keys=("ok","status","shardId","problemHash","encodingHash","searchedAssignments","searchComplete","wholeSpaceSearched","replayHash","nextAction","error")
def projection(row,full):
    if row=="Z3":
        return {k:full[k] for k in ("solver","z3_version","source_queries","positive_control","production_authority")}
    return {"results":[{**{k:x[k] for k in keys if k in x},"witnesses":[c["witness"] for c in x["candidates"]]} for x in full["results"]]}

with tempfile.TemporaryDirectory() as tmp:
    root=pathlib.Path(tmp)
    for name,digest in report["source"]["files"].items():
        if not name.endswith(".png"): continue
        raw=(args.catalog/name).read_bytes()
        check(sha(raw)==digest,"PNG SHA mismatch: "+name)
        with Image.open(io.BytesIO(raw)) as im: data=im.convert("RGB").tobytes()
        check(data[:8]==b"DSGCMR01","Header mismatch")
        n=struct.unpack(">Q",data[8:16])[0]; payload=data[48:48+n]
        check(len(payload)==n and hashlib.sha256(payload).digest()==data[16:48],"ZIP integrity mismatch")
        dest=root/pathlib.Path(name).stem; dest.mkdir()
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            manifest=json.loads(archive.read("manifest.json"))
            check(set(archive.namelist())==set(manifest["files"])|{"manifest.json"},"Manifest member mismatch")
            for member,digest in manifest["files"].items():
                check(pathlib.Path(member).name==member,"Unexpected path")
                blob=archive.read(member)
                check(sha(blob)==digest,"Manifest SHA mismatch")
                (dest/member).write_bytes(blob)
    (root/"runner.mjs").write_text(runner)
    total_full=total_compact=adaptive=0
    for row in report["public_native_results"]:
        name=row["workload"]; full=row["full_payload"]; raw=canon(full); digest=sha(raw)
        compact=canon({**projection(name,full),"full_sha256":digest})
        check(digest==row["full_sha256"] and compact==canon(row["compact_payload"]),"Record/projection mismatch "+name)
        check(sha(raw+b"x")!=digest,"Tamper control failed")
        a,b=count(raw),count(compact)
        check((a,b)==(row["full_payload_tokens"],row["compact_payload_tokens"]),"Token mismatch "+name)
        total_full+=a; total_compact+=b; adaptive+=min(a,b)
        if args.execute:
            if name=="Z3":
                cmd=["python",str(root/"CMR-CAP-Z3-SMT2-R2"/"check-z3.py")]
                for _ in range(10):
                    got=json.loads(subprocess.check_output(cmd,text=True))
                    check(got==full,"Z3 differs (check libz3 version and output)")
            else:
                cmd=["node",str(root/"runner.mjs"),str(root/("CMR-CAP-"+("AIMO-SHARD" if name=="AIMO" else name)+"-R2")),name.lower(),"2" if name=="AIMO" else "1"]
                got=json.loads(subprocess.check_output(cmd,text=True))
                check(canon(got)==raw,"Native solver output mismatch "+name)
        print(name,a,"->",b,"PASS", "native rerun" if args.execute else "record verification")
    smt=report["smt2_input_experiment"]; source=(root/"CMR-CAP-Z3-SMT2-R2"/"dsg-claim-gate-invariants.smt2").read_bytes()
    check(sha(source)==smt["source_sha256"],"SMT2 SHA mismatch")
    check((count(source),count(canon(smt["reference"])))==(smt["full_payload_tokens"],smt["compact_payload_tokens"]),"SMT2 count mismatch")
    a=report["aggregation"]["public_only"]
    check((total_full,total_compact,adaptive)==(a["full"],a["compact"],a["adaptive"]),"Aggregate mismatch")
    print("Public totals", total_full,"->",total_compact,"adaptive",adaptive,"; SMT2 input",smt["full_payload_tokens"],"->",smt["compact_payload_tokens"])
    print("Private Physics figures are owner-attested only, excluded from this verification.")
