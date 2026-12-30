# CMR R4 · Clark Free execution report

**30 December 2026 · 12:09:59 ICT** (evidence generation time) · Local CPU sandbox · Public synthetic inputs

**ผลรันสด 82.00%** จาก 35,022 เหลือ 6,303 โทเคน คำนวณใหม่ 3 ครั้งและอ่านผลจากแคช 30 ครั้ง ผลทั้ง 33 รายการตรงกับชุดเดิม ตัวเลข 82.01% มาจากการนับข้อมูลที่บันทึกไว้เมื่อ 27 ธันวาคม ขนาดข้อความที่ลดลงยังใช้สรุปค่าใช้จ่าย API จริงไม่ได้

[Download the original JSON](https://raw.githubusercontent.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/4803d17f2287d6c2697624c1199dbab97abb78fa/evidence/CMR-CROSS-JOB-INDEPENDENT-REPRO-2026-12-30.json) · [Browse all 33 calls](CMR-CROSS-JOB-INDEPENDENT-REPRO-2026-12-30.json) · [Archived comparison](CMR-CROSS-JOB-BENCHMARK-2026-12-27.json) · [SDK tested](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/tree/3c1af906a69da290ff10786b7b20f4dbe23a91c1/sdk/r3r4-r1)

## Results by job

| Job | Worker / scale | Cold wall time (ms) | Cache hits | Full tokens | Compact tokens |
|---|---|---:|---:|---:|---:|
| A | 137 / 7 | 17690.985 | 10 | 11743 | 2145 |
| B | 138 / 7 | 16822.699 | 10 | 11568 | 2068 |
| C | 137 / 8 | 16788.666 | 10 | 11711 | 2090 |
| Total | 3 jobs | — | 30 | 35,022 | 6,303 |

Each row includes one cold computation and ten repeated requests. Clark started with an empty shared cache and launched a fresh Node.js process for each MCP stdio call. The order was ABC followed by ABCCBA five times. The median wall time for cache hits was 50.34 ms. All 30 hits returned the original record with zero additional kernel calls. These timings measure retrieval separately from computation.

## Why the percentages differ

The archived strings yield 35,027 → 6,303 tokens (82.00531%). Fresh timing values changed the full total by five tokens. All 33 compact strings and full records matched the archive. Counting each string separately and applying `100 × (1 − compact total / full total)` gives **82.00274%** for the fresh run. The compact projection selects fields from the full response. The SDK still returns the full record.

This evidence covers the public SDK in a local sandbox. Production traffic, billed provider tokens, GPU performance and customer savings remain unverified. The JSON contains the commands and harness source under `commands` and `harness_sources`. The SHA-256 below checks file integrity. It does not authenticate the execution environment.

## Verify the downloaded evidence

Save the JSON with its original name, install `python -m pip install tiktoken==0.12.0` and run this Python code in the same directory with assertions enabled. This recounts the captured payloads without running the SDK again. Expected output is `35022 6303 82.00274`.

```python
from pathlib import Path
import hashlib, json, tiktoken

raw = Path("CMR-CROSS-JOB-INDEPENDENT-REPRO-2026-12-30.json").read_bytes()
assert hashlib.sha256(raw).hexdigest() == "d71642806bc55ade337bede3d74e2185ef2418f27d0f8c5aff5cff4ec499ca04"
calls = json.loads(raw)["fresh_execution"]["calls"]
enc = tiktoken.get_encoding("o200k_base")
cold = {}
full = compact = 0
assert len(calls) == 33
for i, row in enumerate(calls):
    x = json.loads(row["full_payload"])
    record = x["record"]
    key = record["job_id"]
    assert record == row["record"]
    assert x["cache_hit"] == (i >= 3)
    assert x["kernel_invocations"] == int(i < 3)
    if i < 3:
        assert key not in cold
        cold[key] = record
    assert record == cold[key]
    f = len(enc.encode(row["full_payload"]))
    c = len(enc.encode(row["compact_payload"]))
    assert (f, c) == (row["full_tokens"], row["compact_tokens"])
    full += f
    compact += c
assert (full, compact) == (35022, 6303)
print(full, compact, round(100 * (1 - compact / full), 5))
```
