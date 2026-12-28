# CMR multi-solver token benchmark — 2026-12-28

**Public reproducible subset: 7,881 → 1,725 output payload tokens (78.11% fewer); 70/70 exact repeated native records.** Selecting the smaller representation per workload gives 1,702 tokens (78.40% fewer).

| Workload | Full | Compact | Reduction | Verification |
|---|---:|---:|---:|---|
| QUBO | 1,289 | 269 | 79.13% | 10/10 repeats; min −3, index 1 |
| Ising | 1,288 | 284 | 77.95% | 10/10 repeats; min −8, index 6 |
| AIMO (four partitions of QUBO/Ising) | 5,237 | 1,082 | 79.34% | 40/40 repeats; same global minima |
| Z3 | 67 | 90 | **−34.33%** | 10/10 runs; 5 UNSAT, positive SAT |
| Physics Kernel (private, owner-attested) | 906 | 557 | 38.52% | 10/10; 3 → 1 candidates, filter-only |

The aggregate including the private Physics run is 8,787 → 2,282 (74.03% fewer); adaptive representation 2,259 (74.29% fewer), and 80/80 repeats. The private run is **not publicly reproducible**; only its aggregate measurements are disclosed. Separately, referring to SMT2 input by a digest reduces the measured input representation from 355 → 57 tokens (83.94%), but the local resolver must still retrieve the complete 1,576-byte SMT2 source. The private physics candidate filtering experiment measured 286 → 204 candidate-context tokens (28.67%). Neither of these input measurements is added to output savings.

## Verify without trusting a screenshot

- [Complete public native and compact records, source SHA-256, counts and limits](./CMR-MULTI-SOLVER-TOKEN-PUBLIC-2026-12-28.json)
- [Verification script](./verify_multi_solver_tokens.py)
- [Original PNG source capsules at the pinned commit](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/tree/3c495d248e6ecfa81e96c36afee0a7a2bd90cd94/catalog)

Download the repository and the four original capsules from the pinned catalog. Review their source before executing. The verifier checks all capsule and manifest hashes, reconstructs the full and compact canonical JSON, checks their SHA-256 and recounts tokens (o200k_base, tiktoken 0.12.0). With `--execute`, it runs original QUBO/Ising/AIMO and Z3 source against golden fixtures and checks exact native results and 70 repetitions. Tested on Python 3.12.16, Node 24.24.0, libz3 4.13.3.0; Z3 adapter changes only the logic declaration QF_Bool to QF_UF (assertions unchanged). Install Pillow and tiktoken in an isolated environment and use the appropriate libz3 and Node versions.

```sh
python -m pip install Pillow tiktoken==0.12.0
python evidence/verify_multi_solver_tokens.py evidence/CMR-MULTI-SOLVER-TOKEN-PUBLIC-2026-12-28.json catalog
# After inspecting the pinned source:
python evidence/verify_multi_solver_tokens.py evidence/CMR-MULTI-SOLVER-TOKEN-PUBLIC-2026-12-28.json catalog --execute
```

The default is record and integrity verification without executing capsule code. The native rerun is a separate check. The public reproduction was executed locally successfully before publishing this record. Independent reviewers are invited to run it themselves.

## Truth boundary

Synthetic, bounded deterministic jobs; AIMO partitions are the same solver family, not an additional independent algorithm. Full result data must remain retrievable by digest; digest-only references cannot reconstruct arbitrary data. The adaptive projection is experimental, not the default SDK feature. No model provider was called; the benchmark measures local payload tokens, not total model tokens, actual API spend, GPU replacement, kernel acceleration or production readiness. Z3 demonstrates a counterexample to universal token savings; for tiny native responses the original is smaller.

[CMR product/demo](https://infused-byte-ubf9v49.shipstatic.com/)
