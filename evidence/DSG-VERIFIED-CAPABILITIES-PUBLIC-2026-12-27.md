# DSG ONE & CMR — Public Capability Evidence Record

**Date:** 2026-12-27 (ICT)  
**Status:** Owner-operated, bounded verification report. This is not an independent third-party audit, a production certification, or a claim that CMR universally replaces GPUs.

## 1. Product architecture

- **MAKK8:** deterministic decision-rule evaluation with named rejection reasons.
- **Spacetime:** plan-bound authorization, governed Route execution, customer-controlled evidence, and offline signed entitlement verification.
- **CMR:** deterministic computation, repeatable receipts, direct-coordinate computation experiments, and verifiable output comparisons.

The components have been tested in their respective scopes. A fresh combined production customer transaction across all three components is not asserted.

## 2. CMR results

| Test | Observed result | Scope |
|---|---|---|
| Public SDK repeat | 10/10 identical warm receipts; zero new kernel calls; 11,743 → 2,145 tokens (81.73%) | Experimental compact projection of receipt, not live billing |
| Public SDK cross-job | 3 cold jobs, 30/30 identical warm receipts across separated job identities; 35,027 → 6,303 tokens (82.01%) | Experimental compact projection, independent NumPy corroboration |
| R3 direct coordinate | 10,054 positions matched full reference; all 83,012 logical workers sampled at one position each | Synthetic deterministic R3 source, local CPU |
| R3 Tesla T4 | 3 workers × 3,499,200 values × 2 GPU runs, 20,995,200 checked output values; 6/6 SHA-256 match; zero scalar mismatches | Actual CUDA calculation on NVIDIA Tesla T4 |
| 10-workload GPU suite | 20/20 full output hashes; 8,087,936 checked output values | Actual R4 action plus nine experimental structured workloads: integer/FP32 matrix multiply, convolution, reduction, linear/ReLU, QUBO, Ising, FP32 elementwise arithmetic, prefix sums |
| R4 numerical limits | 3 actual SDK boundary requests match physical T4; 12 diagnostic GPU scenarios | Intentional differences when arithmetic precision/order/rounding/overflow or input data changes |
| Real-data model experiment | 320 handwritten digits encoded in PNG; 10/10 perceptron training epoch weight hashes matched CPU and T4; 56/64 held-out classifications correct on both; 3/3 inference comparisons matched | Deterministic integer multiclass perceptron, experimental pipeline; not a large model or existing production SDK mode |
| Tiny Transformer | 2,464 trainable parameters; 17/17 baseline/changed-context selected tokens matched CPU and T4; 2,124 FP32 logit comparisons, max absolute error 9.5367431640625e-7 | Experimental small causal character Transformer; CPU training, GPU forward. 1,250 float bit patterns differed. A deliberately near-tied constrained decoding control produced different selected tokens. |
| Parallel R4 output verification | 432 tested jobs; 1,511,654,400 checked scalar results, all full output digests matched independent NumPy references | Repeated evaluations of 16 distinct fixtures on one g4dn.xlarge Windows host (4 vCPU + T4). CPU stream median 12.3417 jobs/s, T4 batched dispatch + host readback + digest 11.7740 jobs/s. These are the best measured tested settings, not theoretical peak compute or API delivery. |

For the last test, CPU streamed the entire output into a digest without materializing the full result array. The T4 produced full result buffers, read back to host and then hashed. The T4 kernel-only phase was substantially faster than its end-to-end output-verification phase. No conclusion about universal hardware replacement is warranted.

## 3. Governance results

| Component | Observed local-source result | What it establishes |
|---|---|---|
| MAKK8 | 8/8 expected individual rule outcomes; 10 good→bad→good repeated sequences; 2 strict input-type checks; a valid transition generated a record hash | Reproducible conditional policy assessment from supplied facts. It does not itself independently verify caller-provided facts, external identity, or source truth. |
| Spacetime | 6/6 local source fixture assertions: licensed route composition/execution, entitlement capacity, unlicensed and unbound request rejection, evidence integrity, MCP discover→compose→execute→verify with a temporary durable store | Local functional evaluation with a test-only entitlement key and dummy adapter. No live external effect or private commercial binary equivalence claimed. |
| Goal-first Laplacian | Fixed 12-node zero-sum target reconstructed exactly; independent verifier valid | Exact rational solver for the tested graph/contract, not general intelligence or arbitrary optimization proof. |

## 4. Evidence identifiers and public reproduction

R3 worker 137 output SHA-256:
`946520937a7e282b7490494b727334d6c9f92343eaa16e29816d3f85bcba9da7`

R4 worker 137, scale 7 action (Float64 LE) SHA-256:
`d794cbfbd4ebf974c3835d07fae7bfb9ef7914002c25618c3b9ab9ad4c8d9351`

Public, pinned artifacts:

- [SDK repeat-call evidence](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/blob/fa94d26b8654fe7c41b61fb8e46c06376ae535e2/evidence/CMR-REPEAT-CALL-BENCHMARK-2026-12-27.json)
- [Cross-job benchmark evidence](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/blob/0cef8baec1839636bf8b7f8a4603fcee6fba38ae/evidence/CMR-CROSS-JOB-BENCHMARK-2026-12-27.json)
- [Spacetime source snapshot](https://github.com/tdealer01-crypto/DSG-Spacetime-Source/tree/1cea71b4446120b7d87bc7739fecbd314edcf328)

The newer GPU/model/throughput reports above are owner-operated measurements. Full reproduction bundles and infrastructure-specific records are retained privately for controlled technical review. This public index does not make them independently reproducible by itself. Public SDK artifacts are supplied under their respective license terms.

## 5. Cost context

In the bounded R4 parallel output-verification experiment, same measured throughput projected onto December 2026 US East (N. Virginia) On-Demand rates would imply approximately USD 1.68 per 100,000 verified T4 Windows jobs and USD 0.40 per 100,000 CPU-only Linux jobs. CPU-only scenario assumes the measured CPU throughput is retained on the selected c7i.xlarge. This is modeled compute allocation, not a measured invoice or guarantee; the CPU-only instance was not benchmarked. Idle time, disks, network, taxes, cooling and provider API charges are excluded. Both backends can use caching.

## 6. Truth boundary

- Exact integer/rational agreements do not imply general FP32/FP64 bitwise equivalence. Near-ties can change outputs.
- Logical worker slots are not allocated VRAM; a procedural representation is not lossless compression of arbitrary data.
- A successful receipt proves the stated tested computation and integrity within its scoped contract, not universal correctness, actor honesty, or legal compliance.
- Local experiments and the dated Spacetime production snapshots are separate evidence; no fresh production E2E, tenant isolation, billing, large-language-model training, GPU energy savings, or universal GPU replacement is claimed.

## Pilot

[CMR Pilot and contact](https://mystic-zone-rr4q29t.shipstatic.com/). We welcome a constrained customer workload, a clearly specified acceptance test, and independent technical review.
