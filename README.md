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
