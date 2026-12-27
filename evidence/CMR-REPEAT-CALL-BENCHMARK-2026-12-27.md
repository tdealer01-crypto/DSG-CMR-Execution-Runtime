# CMR repeated MCP tool calls — Evidence & Cache Note

**Observed 27 December 2026 · public research fixture · not production certification**

[Immutable original machine-readable evidence](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/blob/fa94d26b8654fe7c41b61fb8e46c06376ae535e2/evidence/CMR-REPEAT-CALL-BENCHMARK-2026-12-27.json) · [Pinned SDK reproduction guide](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/tree/176d2fbaf0f653bb4833241bd1e96d1c6cc2776a/sdk/r3r4-r1)

> **Evidence & Cache Note:** Repeat-call latency reduction in this record (cold ~13.420 s vs. median replay 59.311 ms wall / 0.134 ms SDK) reflects a replay cache hit (`kernel_invocations: 0`), not kernel speedup. The cache key binds SDK version, source and ROM SHA-256 hashes, mode, worker, and scale—so changes to valid normalized input parameters produce a new job ID. Verification goes beyond stored hashes via independent NumPy recomputation cross-checked against the SDK, including exact inverse recovery within the local CPU JSON-RPC stdio fixture. These results do not certify GPU performance, power draw, API costs, or production readiness.

The evidence file is published at commit `fa94d26b8654fe7c41b61fb8e46c06376ae535e2`; that is the **evidence publication commit**, not a claim that the SDK source originated in that commit. The executed package is the original public SDK PNG pinned below. The evidence file remains unchanged.

## Observed results

| Metric | Result |
| --- | ---: |
| Cold wall time | 13,419.895 ms |
| Identical repeated `cmr_run` requests | 10 |
| Exact receipt matches | 10/10 |
| New kernel invocations on repeats | 0 |
| Median SDK cache-hit elapsed time | 0.134 ms |
| Median wall time, fresh process per call | 59.311 ms |
| Full → compact prototype payload tokens (o200k_base, all 11 calls) | 11,743 → 2,145 (81.73% fewer) |
| Independent numerical verification | PASS, exact digests and zero reverse errors |

**Method:** `mode=r4, worker=137, scale=7`, 3,499,200 fixed synthetic values, isolated local CPU, Node.js v24.24.0, Python 3.12.16, NumPy 2.3.5, tiktoken 0.12.0. Eleven `cmr_run` calls made using JSON-RPC over stdio in separate Node processes (one cold and ten repeat calls); a separate `cmr_replay` lookup also recovered the exact receipt. The token count includes only the actual textual tool payload versus the compact projection; no chat framing, API usage, model response quality or bill was measured. The public SDK still returns its full record by default.

## How to reproduce and check scope

1. Download the [exact public SDK PNG](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/blob/176d2fbaf0f653bb4833241bd1e96d1c6cc2776a/sdk/r3r4-r1/CMR-Agent-SDK-R3R4-R1-PUBLIC.png). SHA-256: `5839ea76bdfe7206ef4f5628594ff24c1658a70380ce8f205812bf1e381d2c1f`. Follow the pinned SDK guide to verify and recover the 18 files in a fresh isolated directory; inspect the source before running.
2. Use a fresh local cache directory. Send the JSON-RPC `tools/call` request for `cmr_run` with arguments `{"mode":"r4","worker":137,"scale":7}` via the included `mcp.cjs` once, then ten times with identical arguments and the same cache; use a fresh Node process for each call to match the wall-time measurement. Compare the saved full `record`, exact job ID, input parameters, status, value and error counts, output digest, receipt integrity digest, cache-hit flag and kernel count. A fresh run's timings will vary.
3. Run the separately included `python verify_independent.py --worker 137 --scale 7`. Compare raw data (`source_sha256` in the R4 SDK result), original PNG, output and action digests, values and groups; check zero inverse recovery errors. The independent verifier does not recreate every SDK-specific evidence field.
4. Download the original JSON above and compare SHA-256: `9cf2e6fac7465613a007761e5cd9de1c5d5e9306037b178b92f255cb255b18b5`. The `cold` and ten `replays` entries include the exact full `raw` text and projected `compact` text; compute token counts independently using tiktoken 0.12.0 with `o200k_base` or `cl100k_base`. Compare `token_counts` and `acceptance_field_match_all_11`.

### Cache integrity boundary

The public SDK derives a deterministic key by SHA-256 hashing the JSON-serialized array of SDK version, source hash, ROM hash, normalized mode, worker and scale. It checks the receipt schema, job key, result status, value/error counts, canonical record integrity digest and R4 evidence digest on read; invalid or interrupted state does not authorize automatic recomputation. This is a local, trusted-cache design. A privileged writer who can change both content and checksums is outside its protection scope. Neither hashes nor repeat retrieval alone are proof of a run against an untrusted remote service, tenant isolation or a production security guarantee.

**License:** Public research SDK terms apply; commercial use requires prior written authorization. No private runtime or customer data is included in the evidence.
