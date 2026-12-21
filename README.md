# CMR BYBY R9 — Standalone Runtime

Public source snapshot of the R9 candidate by Thanawat Suparongsuwan. CMR is separate from DSG ONE.

- [Source code and tests](source/): exact bytes from the signed bundle's payload.
- [Download signed bundle](artifacts/CMR-BYBY-R9-SIGNED-BUNDLE.zip) and [SHA-256](artifacts/SHA256SUMS.txt).
- [Terms of use](LICENSE.txt): personal, educational and noncommercial research use under the stated terms. Commercial use requires prior written permission, including internal business use, SaaS, and commercial integration. This is not an open-source license.

## Verification scope

The bundled detached signature verifies against the included public key; trust in the signer's identity requires independent key confirmation. The source manifest matched 12/12 entries and the local offline unit suite passed 7/7. This release does not claim a verified master PNG, live network success, working LLM integration, or production readiness. Historical labels in the signed payload are preserved to keep its bytes intact.

Run the offline suite: `cd source && python -m unittest -v`.

Cite this revision using [CITATION.cff](CITATION.cff). The archived source snapshot has DOI [10.5281/zenodo.25504468](https://doi.org/10.5281/zenodo.25504468).
