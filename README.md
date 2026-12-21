![CMR BYBY R9 — Standalone runtime: pack, verify and replay](docs/cmr-r9-banner.svg)

# CMR BYBY R9

**An offline-first Python prototype for packaging source in PNG pixels, verifying the artifact, and replaying a recorded local job.** This is the public R9 candidate by Thanawat Suparongsuwan. CMR is a separate project from DSG ONE.

[![DOI: 10.5281/zenodo.25504468](https://zenodo.org/badge/DOI/10.5281/zenodo.25504468.svg)](https://doi.org/10.5281/zenodo.25504468)

**[Download the archived source ZIP](https://zenodo.org/records/25504468/files/CMR-BYBY-R9-Zenodo-Source.zip?download=1)** · [Browse the source](source/) · [Cite this version](CITATION.cff) · [Terms of use](LICENSE.txt)

## Start here

| What you want | Where to go |
| --- | --- |
| Download the exact Zenodo ZIP from GitHub | [Download ZIP](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/artifacts/CMR-BYBY-R9-Zenodo-Source.zip) · [SHA-256](artifacts/ZENODO-SHA256SUMS.txt) |
| Inspect the original signed package | [Signed bundle](artifacts/CMR-BYBY-R9-SIGNED-BUNDLE.zip) · [SHA-256](artifacts/SHA256SUMS.txt) |
| Read the implementation | [Runtime](source/runtime.py) · [Goal router](source/agent.py) · [PNG recovery](source/recover.py) · [Signature verification](source/verify_master.py) |

## Why CMR BYBY?

**Run a local job once. Reopen the same result after restart.** The runtime keeps the job ID and result in SQLite. Repeat a completed request with the same key and operation, and it returns the saved result rather than executing again. If a run was interrupted before a result was saved, it stops for review instead of retrying automatically.

**Carry source in a PNG and recover the exact bytes.** The PNG recovery tool checks the payload's SHA-256 before writing it. A separate Ed25519 verifier checks authenticity against a trusted public key; a checksum alone does not identify who signed it.

### What's inside the ZIP?

| File | What the code does |
| --- | --- |
| [`runtime.py`](source/runtime.py) | Stores job IDs, results, and evidence digests in SQLite; checks them on reopen; blocks an automatic retry when the result is unknown. |
| [`agent.py`](source/agent.py) | Maps two supported goals to fixed operations. Unknown goals are blocked; the network example requires explicit approval. |
| [`recover.py`](source/recover.py) | Reads the DSGCMR01 payload from RGB pixels and writes the original ZIP only after the payload hash matches. |
| [`verify_master.py`](source/verify_master.py) | Checks the signed PNG format using a supplied trusted Ed25519 public key. This ZIP contains the verifier, not a master PNG. |
| [`test_runtime.py`](source/test_runtime.py) · [`test_agent.py`](source/test_agent.py) | Seven offline tests, including restart and same-job readback, evidence tamper detection, and blocked requests. |
| [`manifest.json`](source/manifest.json) · [`LICENSE.txt`](LICENSE.txt) | File-by-file hashes and terms for noncommercial use. |

### Complete file list: 18 files

The DOI ZIP contains **4 Python implementation files, 2 Python test files, and 12 supporting files**. The table above lists all six Python files. Here are the other twelve:

| In the archive | Contents |
| --- | --- |
| `README.md` · [`LICENSE.txt`](LICENSE.txt) · `CITATION.cff` | README, project license, and citation as archived at the pinned source commit. The live GitHub README can be newer. |
| [`artifacts/CMR-BYBY-R9-SIGNED-BUNDLE.zip`](artifacts/CMR-BYBY-R9-SIGNED-BUNDLE.zip) · [`artifacts/SHA256SUMS.txt`](artifacts/SHA256SUMS.txt) | Original signed bundle and its SHA-256 checksum. |
| [`source/README.txt`](source/README.txt) · [`source/LICENSE.txt`](source/LICENSE.txt) · [`source/TRUST.txt`](source/TRUST.txt) | Original instructions, license, and trust notes; historical labels are preserved. |
| [`source/manifest.json`](source/manifest.json) · [`source/network.json`](source/network.json) | File fingerprints and a record of the live network probe that failed with `URLError`; neither is executable code. |
| [`source/owner-public.pem`](source/owner-public.pem) · [`source/owner-public.raw`](source/owner-public.raw) | The public verification key in two formats. No private signing key is included. |

The signed bundle contains the original source ZIP, its detached signature, the public key, a checksum file, and verification instructions. It does not contain extra runtime code beyond the six Python files above.

## Try it offline

After reviewing the code, use Python 3.10+ and run from the repository root:

```sh
cd source
python -m unittest -v
python agent.py demo-workspace demo-1 "check runtime"
python agent.py demo-workspace demo-1 "check runtime"
```

The second call reopens the saved local result with the same job ID. This command does not contact the network.

## What has been verified

- **Offline tests:** 7/7 passed. Source manifest: 12/12 entries matched.
- **Signed archive:** the detached signature verifies with the included public key. Confirm the public key independently before trusting the signer's identity.
- **Not established by this snapshot:** a verified master PNG, a successful live network run, an LLM integration, or production readiness. The signed payload is preserved byte-for-byte, including its historical labels.

## License and citation

[License terms](LICENSE.txt) allow personal, educational, and noncommercial research use as stated. **Commercial use, including internal business use, requires prior written permission.** This is not an open-source license.

Cite the archived source as **Thanawat Suparongsuwan · CMR BYBY R9 (R9-candidate)** · DOI [10.5281/zenodo.25504468](https://doi.org/10.5281/zenodo.25504468).

**สรุปภาษาไทย:** ดาวน์โหลดซอร์สและชุดทดสอบเพื่อทดลองออฟไลน์ได้ตามเงื่อนไขใน LICENSE หากจะนำไปใช้เชิงพาณิชย์ต้องขออนุญาตเป็นลายลักษณ์อักษรก่อน
