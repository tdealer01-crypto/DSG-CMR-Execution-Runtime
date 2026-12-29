# CMR — Public capability and evidence update (29 December 2026)

Continuous Materialization Runtime (CMR) is a separate product from DSG ONE. It is a local-first computation and evidence-replay runtime for bounded, governed AI workflows: reuse a verified result when the deterministic job is unchanged; recompute when inputs or rules change; retain evidence for review.

## Evidence at a glance

| Capability | Observed evidence | Boundary |
| --- | --- | --- |
| Compact R4 payload | 35,027 → 6,303 tokens (82.01% reduction); 3 synthetic jobs, 30/30 exact replays | Offline o200k_base token count, not LLM API billing |
| Multi-solver compact payload | 7,881 → 1,725 (78.11% fewer); 70/70 public repeat matches across QUBO, Ising, AIMO and Z3; including owner-attested private Physics: 8,787 → 2,282 (74.03%), 80/80 specimens | Physics is not publicly reproducible. Not an aggregate real customer workload; Z3 alone sometimes grows; SMT2 source-reference test was separate |
| World State R3 live Preview | Owner-recorded signed-in Browser → Runtime → Signed Receipt PASS; 100 objects, 6 frames; Delta 150/600 calculations, 75% reduction | One Preview run; no public customer or Production E2E claim |
| World State R3 elapsed time | Full 1,216.13 ms; Delta 714.86 ms; Crash/Resume 1,038.48 ms; Split Full 1,216.15 ms | Delta 41.2% lower in this run only. Earlier R2 Delta was slower. Not an infrastructure cost or universal speedup claim |
| Crash recovery | Owner-recorded process termination and restart from Partial PNG; same result as Full Run checked by server | Not whole-host recovery; exported partial state alone cannot verify every final point |
| R5 / I/O | Owner-recorded Preview checks 9 and 7 respectively; input 37→19 and output 28→13 tokens in tested fixture | No paid model invocation |
| Node and Web3 | Local node state/replay experiments; 44/44 local dual-chain checks, 18 commitments inspected | Remote Commander target offline; same-checkpoint live anchoring to Solana Devnet and Ethereum Sepolia not established |
| Release readback | Owner's Master Blueprint R3 records Preview DEFAULT V12 READY, frontend deployment PASS; Production V34 READY snapshot | READY is not E2E, security certification, or customer access readiness |

The latest World State figures above are **owner-recorded** in the supplied public Master Blueprint R3, pp. 22–23. They are not independently rerun or live reverified by this documentation update. Earlier World State R2 measurements, local/offline tests and separate solver examples remain historical scoped evidence. There is no claim of physical memory capacity, replacement of all GPU workloads, guaranteed latency, actual API savings, verified AWS cost per Job, independent production tenant isolation, or full BP12 activation. The R3 receipt key supplied with the run checks consistency; long-term signer identity requires a trusted key source.

## Public evidence and reproduction

- [CMR research record (Zenodo DOI 10.5281/zenodo.25732511)](https://doi.org/10.5281/zenodo.25732511) — published R4 and multi-solver evidence; not a certification and not the R3 Preview report.
- [R4 cross-job benchmark JSON](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/blob/0cef8baec1839636bf8b7f8a4603fcee6fba38ae/evidence/CMR-CROSS-JOB-BENCHMARK-2026-12-27.json)
- [Multi-solver token record](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/blob/db9868c390ee6a4d294df2eb9a94dd30f7bc7bbf/evidence/CMR-MULTI-SOLVER-TOKEN-PUBLIC-2026-12-28.md)
- [Public runnable research capsules and SDK](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime): download original PNG bytes rather than social previews, inspect the embedded guide and source, verify the package, run in an isolated local workspace. Report mismatches as well as matches.

## Evaluation proposal

Bring one authorized synthetic or sanitized recurring workload. Compare baseline full payload with compact evidence and replay; verify equivalent outputs and retrievability, measure actual provider-reported tokens, billing, latency and failure cases, and agree thresholds before any commercial commitment. Use only the publicly distributed research packages or explicitly scoped pilots. Personal education and noncommercial research under applicable terms; commercial use requires prior written agreement.

Contact: [Thanawat Suparongsuwan](mailto:t.dealer01@gmail.com). No private Master PNG3D, formula, reader, credentials, private endpoints or customer data is distributed.
