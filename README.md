<div align="center">

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/artifacts/CMR-BYBY-R9-AGENT-READY.png"><img src="artifacts/CMR-BYBY-R9-AGENT-READY.png" alt="CMR BYBY R9 agent-ready source capsule with embedded guide" width="260" height="260"><br><strong>Download R9 PNG with build guide · โหลด PNG พร้อมคู่มือประกอบ</strong></a>

</div>

## Latest CMR research evidence · 30 Dec 2026

**CMR is a separate product from DSG ONE.** A runtime for verifiable computation, compact agent evidence, deterministic replay and checkpoint recovery.

### Clark Free · R4 token benchmark · 30 Dec 2026

[**Live run report · รายงานผลรันสดและวิธีตรวจซ้ำ**](evidence/Clark-R4-Live-Run-2026-12-30.md) · [Fresh evidence and harness](evidence/CMR-CROSS-JOB-INDEPENDENT-REPRO-2026-12-30.json) · [Original payloads](evidence/CMR-CROSS-JOB-BENCHMARK-2026-12-27.json)

| R4 test | Full tokens | Compact tokens | Reduction |
|---|---:|---:|---:|
| Archived strings, recounted | 35,027 | 6,303 | 82.00531% (82.01%) |
| Fresh Clark Free run | 35,022 | 6,303 | 82.00274% (82.00%) |

We counted each payload separately with `tiktoken 0.12.0` / `o200k_base` and calculated `100 × (1 − total compact / total full)`. Each of the 33 calls used a fresh Node process over MCP stdio with a shared local cache. R4 worker/scale pairs were A = 137/7, B = 138/7 and C = 137/8. Order: `ABC` then `ABCCBA` × 5.

Three cold calls executed the kernel once each. All **30/30 cache hits** returned the same records without rerunning the kernel. All 33 records and compact strings matched the archive. Timing fields changed the full total by five tokens. The compact format is a prototype projection. These counts measure synthetic payloads only, with no API billing or production measurement.

**ผลตรวจซ้ำ** นับข้อมูลเดิมได้ 82.01% ส่วนการรันใหม่ได้ 82.00% เมื่อปัดสองตำแหน่ง ข้อมูลเวลาทำให้จำนวนโทเคนต่างกัน 5 โทเคน ผลทั้ง 33 รายการตรงกับชุดเดิม ตัวเลขนี้ใช้กับขนาดข้อความของชุดทดสอบนี้เท่านั้น

JSON SHA-256 `d71642806bc55ade337bede3d74e2185ef2418f27d0f8c5aff5cff4ec499ca04`

### Clark public SDK replay · 30 Dec 2026

[Clark-CMR.json — raw commands and results](evidence/Clark-CMR.json) · [Tested revision](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/tree/3c1af906a69da290ff10786b7b20f4dbe23a91c1)

Clark ran three synthetic R3/R4 jobs in a local CPU sandbox. All **30/30 explicit replays** matched their original receipts. The 30 separate run calls produced 3 computations and 27 cache hits. Changing the R4 worker from 137 to 138 changed both the job ID and output hash.

**ผลทดสอบ Clark** อ่านผลเดิมตรงกัน 30/30 ครั้งจาก 3 งาน การทดสอบนี้วัดขนาดข้อมูลเป็นไบต์ จึงยังไม่ยืนยันอัตราลดโทเคนด้านล่างหรือต้นทุน API จริง

Evidence SHA-256 `7501bd6f55f5f06dd356b5c51590ce42f2fe30b2f78068b247a2766d5f786066`

### Earlier benchmarks and Preview results · 29 Dec 2026

- **82.01% fewer payload tokens** (35,027 → 6,303): three synthetic R4 jobs, 30/30 exact replays; local tokenizer, not API billing.
- **78.11% fewer public multi-solver output payload tokens** (7,881 → 1,725): 70/70 exact repeats; QUBO, Ising, AIMO and Z3. Z3 alone can grow; use the smaller representation when appropriate.
- **World State R3:** owner-recorded signed-in Browser → Signed Receipt PASS on Preview V12; 100 objects, 6 frames, Delta 150/600 calculations (75% fewer); one elapsed-time run 1,216.13 → 714.86 ms. Process crash/resume passed in that fixture. No external-customer E2E or Production readiness claim.
- **Still open:** Remote Commander live cross-machine E2E, same-checkpoint dual-chain live readback, actual AWS cost per Job, broader tenant isolation and BP12 completeness.

[Current product landing page](https://bright-sender-9ht6b93.shipstatic.com/) · [Original visual PNG website](https://auric-photon-c566v4b.shipstatic.com/) · [Published Zenodo research DOI](https://doi.org/10.5281/zenodo.25732511) · [Latest evidence and truth boundaries](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/blob/1f8053cb664963813c98229eaf0217b0e76075fc/evidence/CMR-PUBLIC-CAPABILITY-UPDATE-2026-12-29.md) · [R4 benchmark](evidence/CMR-CROSS-JOB-BENCHMARK-2026-12-27.json) · [Public solver evidence](evidence/CMR-MULTI-SOLVER-TOKEN-PUBLIC-2026-12-28.md)

**Try it yourself:** download the original public capsules below, inspect and run the local verification in isolation, and report both successes and mismatches. Private Master PNG3D, readers and formulas are not distributed. Study and noncommercial research under the applicable license; commercial use requires written agreement.

---

# DSG CMR · Build a runnable capability from a PNG

**One PNG. One runnable capability. Decode it, verify it, and run it locally.**  
**PNG หนึ่งรูป ประกอบเป็นชุดที่รันได้ แกะจากภาพ ตรวจความครบ แล้วสั่งรันในเครื่อง**

**Offline prototype / ต้นแบบออฟไลน์** · This is not a production release or an automatic installer. / ไม่ใช่รุ่น Production และไม่ติดตั้งหรือรันอัตโนมัติ

**Recommended public download / รุ่นแนะนำสำหรับดาวน์โหลด:** CMR BYBY R9 Agent‑Ready, the standalone offline runtime with its embedded build guide. The four R2 PNGs below are optional, independent offline solver examples. / R9 Agent‑Ready คือรุ่นหลักพร้อมคู่มือในภาพ ส่วน PNG R2 ทั้งสี่เป็นตัวอย่างตัวแก้โจทย์ออฟไลน์แยกชุด

**Spacetime is not included / ไม่แจก Spacetime ผ่านชุดนี้.** No Spacetime implementation, configuration, private runtime, credentials, or access grants are distributed here. Commercial use of these CMR packages requires prior written permission. / ชุดแจกไม่มีซอร์สหรือค่าตั้ง Spacetime ไม่มี Private Runtime ข้อมูลรับรอง หรือสิทธิ์เข้าถึงระบบ การใช้ CMR เชิงพาณิชย์ต้องขออนุญาตเป็นลายลักษณ์อักษรก่อน

[Capability Catalogue · แคตตาล็อก PNG รายฟังก์ชัน](catalog/) — separate offline examples. / ตัวอย่างออฟไลน์แยกชุด

| English | ไทย |
| --- | --- |
| **The image is the package input.** Its pixels carry the components needed to assemble the local package, including runnable code and test fixtures. A compatible decoder reconstructs it; opening the picture alone does not run anything. | **ใช้ภาพเป็นต้นทางของการประกอบ** พิกเซลบรรจุส่วนประกอบของชุดรัน รวมทั้งโค้ดและข้อมูลทดสอบ ใช้ตัวถอดที่รองรับเพื่อประกอบชุดกลับมา การเปิดดูรูปอย่างเดียวไม่ได้รันโปรแกรม |
| **Run once, reopen the same result.** A completed local job can be reopened after restarting the process, with the same Job ID and without executing it again. | **รันครั้งเดียว เปิดผลเดิมได้** แม้เริ่มโปรเซสใหม่ ก็เปิดงานที่เสร็จแล้วด้วย Job ID เดิมได้โดยไม่รันซ้ำ |

## Assemble and run from the PNG · ประกอบและรันจาก PNG

[Download the agent-ready PNG](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/artifacts/CMR-BYBY-R9-AGENT-READY.png) · [ไฟล์ต้นฉบับ R9 / Original signed-payload container](https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/artifacts/CMR-BYBY-R9-OFFICIAL-MASTER.png)

| English | ไทย |
| --- | --- |
| **1. Download the original file.** Click the image at the top, not a screenshot or social preview. Pass the PNG itself or its raw link to your agent. | **1. โหลดไฟล์จริง** กดรูปด้านบน ไม่ใช้ภาพแคปหรือภาพตัวอย่างจากโซเชียล ส่งไฟล์ PNG หรือ raw link ให้เอเจนต์ได้เลย |
| **2. Read the embedded guide and assemble.** In PNG iTXt, read `CMR-Agent-Guide` and inspect `CMR-Assembly-Python`. With Python 3.10+ and Pillow, save the latter as `assemble_cmr.py` and run `python assemble_cmr.py CMR-BYBY-R9-AGENT-READY.png cmr-r9` from the folder with both files. This checks the known R9 ZIP digest and restores 13 files without executing them. | **2. อ่านคู่มือและประกอบ** ให้เอเจนต์อ่าน `CMR-Agent-Guide` และตรวจตัวถอด `CMR-Assembly-Python` ใน metadata ของ PNG ใช้ Python 3.10+ และ Pillow บันทึกตัวถอดเป็น `assemble_cmr.py` แล้วใช้คำสั่งข้างซ้าย ระบบจะตรวจแฮช ZIP และประกอบ 13 ไฟล์โดยยังไม่รัน |
| **3. Test offline.** Inspect the unpacked source, then run `cd cmr-r9` and `python -m unittest -v`. Run `python agent.py ./workspace demo1 "check runtime"` twice from that same folder. Verified locally: 7/7 tests passed and the two processes returned the same Job ID. | **3. ทดสอบออฟไลน์** ตรวจซอร์สก่อน เข้าโฟลเดอร์ `cmr-r9` แล้วใช้คำสั่งเทสต์ข้างซ้าย รันคำสั่งตัวอย่างซ้ำสองครั้งจากโฟลเดอร์เดิม ผลที่ยืนยันในเครื่องทดสอบคือผ่าน 7/7 และได้ Job ID เดิมทั้งสองโปรเซส |

**Agent prompt / ข้อความส่งให้เอเจนต์:** “Download the original bytes, read `CMR-Agent-Guide`, then verify and assemble R9 and run the offline tests in an isolated workspace.” / “ดาวน์โหลดไฟล์ต้นฉบับ อ่าน `CMR-Agent-Guide` ตรวจและประกอบ R9 แล้วทดสอบออฟไลน์ในพื้นที่แยก”

Agent-ready PNG SHA-256: `429a6e2998d34d84b7980d17810cbdd0c7b1947a982d439504c91980b28c129c`. It preserves the R9 pixels, ZIP and embedded signature; **the added guide is not signed**. / พิกเซล ZIP และลายเซ็นของชุดซอร์สเดิมไม่เปลี่ยน **คู่มือที่เพิ่มไม่ได้อยู่ในลายเซ็น**

### Create a capsule · สร้าง PNG แบบเดียวกัน

| English | ไทย |
| --- | --- |
| Pack only the files you intend to share into a ZIP. Build the `DSGCMR01` byte stream: 8-byte magic, unsigned 64-bit big-endian ZIP length, 32 raw SHA-256 bytes, then the ZIP. Pad to a suitable RGB canvas size, map the bytes row by row, and save as lossless PNG. If publishing an unsigned capsule, label it unsigned; do not copy the R9 signature. Decode the output and compare every restored byte to the original before sharing. | แพ็กเฉพาะไฟล์ที่ต้องการแจกเป็น ZIP ใส่หัว `DSGCMR01` 8 ไบต์ ตามด้วยความยาว ZIP 8 ไบต์แบบ big-endian ค่า SHA-256 แบบไบต์ 32 ไบต์ แล้วต่อด้วย ZIP เติมให้พอดีกับภาพ RGB จัดเรียงทีละแถวแล้วบันทึกเป็น PNG แบบไม่สูญเสียข้อมูล ชุดใหม่ที่ไม่ได้เซ็นต้องระบุว่าไม่ได้เซ็นและห้ามนำลายเซ็น R9 มาใช้ ตรวจถอดกลับให้ตรงทุกไบต์ก่อนเผยแพร่ |

## Governed execution, replay, and evidence · การคุมงาน การเปิดผลเดิม และหลักฐาน

| English | ไทย |
| --- | --- |
| **Governed execution.** Check the operation before it runs. Unsupported operations are blocked, and the network example requires explicit approval. | **คุมก่อนรัน** ตรวจชนิดงานก่อนลงมือ บล็อกคำสั่งที่ไม่รองรับ และต้องอนุญาตก่อนใช้ตัวอย่างเครือข่าย |
| **Deterministic replay.** Reopen the saved result with the same job key and operation. If the job stopped before saving a result, stop for review rather than retry automatically. | **เปิดผลเดิมแบบตรวจสอบได้** ใช้คีย์และคำสั่งเดิมเพื่ออ่านผลที่บันทึกไว้ ถ้างานค้างก่อนบันทึกผล ระบบจะหยุดให้ตรวจแทนการลองใหม่เอง |
| **Evidence verification.** SHA‑256 detects changed bytes. Ed25519 verifies the signed source against a supplied public key; it does not prove the job ran or the result is correct. | **ตรวจหลักฐาน** SHA‑256 ตรวจว่าไบต์เปลี่ยนหรือไม่ ส่วน Ed25519 ตรวจลายเซ็นของซอร์สด้วยกุญแจสาธารณะที่ให้มา ไม่ได้ยืนยันว่ารันงานจริงหรือผลถูกต้อง |
| **Durable storage and archival.** SQLite retains local results across processes. Zenodo archives the source snapshot under DOI **10.5281/zenodo.25504468**. | **เก็บผลข้ามโปรเซสและเก็บชุดอ้างอิง** SQLite เก็บผลงานในเครื่อง ส่วน Zenodo เก็บซอร์สฉบับอ้างอิงด้วย DOI **10.5281/zenodo.25504468** |
| **Separate solver work.** Z3/SMT‑LIB 2, AIMO, QUBO, and Ising are not included in the R9 PNG. | **งาน solver แยกต่างหาก** Z3/SMT‑LIB 2, AIMO, QUBO และ Ising ไม่ได้บรรจุใน PNG R9 นี้ |

## Pick a function by its image · เลือกฟังก์ชันจากรูป

Tap the image next to each description to download that original PNG. These offline capsules are separate from the R9 download above and do not include Spacetime.

กดรูปข้างคำอธิบายเพื่อโหลด PNG ของฟังก์ชันนั้น ตัวอย่างออฟไลน์เหล่านี้แยกจาก R9 ด้านบน และไม่มี Spacetime

### Z3 / SMT-LIB 2

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-Z3-SMT2-R2.png"><img src="catalog/CMR-CAP-Z3-SMT2-R2.png" alt="Z3 / SMT-LIB 2 — original runnable PNG" width="640"><br><strong>Download PNG to build and run · โหลด PNG ไปประกอบแล้วรัน</strong></a>

| English | ไทย |
| --- | --- |
| Original formal model; real Z3 returned UNSAT for all five forbidden claims, with a SAT positive control. | ใช้โมเดลจริง Z3 ให้ UNSAT 5 กรณีที่ต้องบล็อก และ SAT ในกรณีควบคุมที่อนุญาต |

### AIMO Shard Solver

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-AIMO-SHARD-R2.png"><img src="catalog/CMR-CAP-AIMO-SHARD-R2.png" alt="AIMO Shard Solver — original runnable PNG" width="640"><br><strong>Download PNG to build and run · โหลด PNG ไปประกอบแล้วรัน</strong></a>

| English | ไทย |
| --- | --- |
| Original TypeScript shard core; QUBO and Ising golden fixtures pass. Hosted and native services not tested. | ใช้แกน TypeScript จริง ผ่านชุดทดสอบ QUBO และ Ising ไม่อ้างว่าบริการ Hosted หรือ Native ผ่าน |

### QUBO

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-QUBO-R2.png"><img src="catalog/CMR-CAP-QUBO-R2.png" alt="QUBO — original runnable PNG" width="640"><br><strong>Download PNG to build and run · โหลด PNG ไปประกอบแล้วรัน</strong></a>

| English | ไทย |
| --- | --- |
| Original exact-solver path reproduced the expected minimum −3 across 8 assignments. | ใช้แกนเดิมคำนวณครบ 8 แบบ ได้ค่าต่ำสุด −3 ตรงกับชุดทดสอบ |

### Ising

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-ISING-R2.png"><img src="catalog/CMR-CAP-ISING-R2.png" alt="Ising — original runnable PNG" width="640"><br><strong>Download PNG to build and run · โหลด PNG ไปประกอบแล้วรัน</strong></a>

| English | ไทย |
| --- | --- |
| Original exact-solver path reproduced the expected minimum −8 across 8 spin assignments. | ใช้แกนเดิมคำนวณครบ 8 สถานะ ได้ค่าต่ำสุด −8 ตรงกับชุดทดสอบ |

**Catalogue R2: tested locally from exact-source capsules.** / แคตตาล็อก R2 ทดสอบรันจากภาพด้วยซอร์สจริงแบบออฟไลน์ ไม่รวม Spacetime และไม่เปลี่ยน R9

## What the code does · โค้ดข้างในทำอะไร

| English | ไทย |
| --- | --- |
| **PNG recovery and signature verification:** recover the ZIP from RGB pixels, check its digest, and verify the signature using a trusted public key. | **กู้ไฟล์จาก PNG และตรวจลายเซ็น:** อ่านพิกเซล RGB คืนเป็น ZIP ตรวจแฮช และตรวจลายเซ็นด้วยกุญแจสาธารณะที่เชื่อถือได้ |
| **Goal router and local runtime:** select only supported operations, store results and digests, and reopen completed jobs without re-execution. | **ตัวเลือกคำสั่งและตัวรันในเครื่อง:** รับเฉพาะงานที่รองรับ เก็บผลกับแฮช และเปิดงานเดิมโดยไม่รันซ้ำ |
| **Offline tests:** two test files cover seven cases, including restart readback, changed evidence, and blocked operations. | **ชุดทดสอบออฟไลน์:** สองไฟล์ทดสอบรวมเจ็ดกรณี เช่น เปิดผลหลังรีสตาร์ต ตรวจพบหลักฐานที่ถูกแก้ และบล็อกคำสั่งนอกขอบเขต |

## Verification and license · ผลตรวจและสิทธิ์ใช้งาน

| English | ไทย |
| --- | --- |
| **Verified:** 13 files recovered byte for byte, 12/12 manifest checks, and 7/7 offline tests. The embedded ZIP signature verified with the supplied public key; key ownership was not independently established. It does not cover the entire PNG or the added guide. Live networking and production readiness are not verified. | **ผลตรวจ:** กู้ตรงต้นฉบับ 13 ไฟล์ ตรวจ manifest ผ่าน 12/12 และเทสต์ออฟไลน์ผ่าน 7/7 ลายเซ็นของ ZIP ข้างในตรวจผ่านด้วยกุญแจสาธารณะที่ให้มา แต่ยังไม่ได้ยืนยันเจ้าของกุญแจอย่างอิสระ ลายเซ็นไม่ครอบคลุมทั้ง PNG หรือคู่มือที่เพิ่ม ยังไม่ยืนยันการรันผ่านเครือข่ายจริงหรือความพร้อม Production |
| **Commercial use requires prior written permission.** Personal, educational, and noncommercial research use are permitted under the license terms. CMR is separate from DSG ONE. | **ใช้เชิงพาณิชย์ต้องขออนุญาตเป็นลายลักษณ์อักษรก่อน** ใช้ส่วนตัว เพื่อการศึกษา และวิจัยที่ไม่ใช่เชิงพาณิชย์ได้ตามเงื่อนไข CMR เป็นคนละโปรเจกต์กับ DSG ONE |

GitHub distributes recoverable PNGs, not loose source files. [The Zenodo DOI](https://doi.org/10.5281/zenodo.25504468) identifies the original R9 source snapshot, not the agent-ready PNG or the four R2 capsules.  
GitHub แจกเป็นภาพ PNG ที่ประกอบได้ ไม่ลงซอร์สแยกเป็นไฟล์ [DOI ใน Zenodo](https://doi.org/10.5281/zenodo.25504468) อ้างอิงซอร์ส R9 ต้นฉบับ ไม่ใช่ไฟล์ PNG รุ่นมีคู่มือหรือภาพ R2 ทั้งสี่

## CMR R3+R4 Agent SDK R1 · Public research edition

[Download the original SDK PNG and read the reproducible test guide](sdk/r3r4-r1/README.md). **Don't take our word for it: run the tests.** It adds bounded local tool calls, persistent Job IDs, and repeat-result retrieval; it does not increase physical CPU/GPU power. Independent review and limitations are included. Noncommercial research use only unless separately authorized; Spacetime is excluded.

[ดาวน์โหลด PNG ต้นฉบับและคู่มือทดสอบเอง](sdk/r3r4-r1/README.md) SDK เพิ่มการเรียกเครื่องมือในเครื่อง การเก็บ Job ID และผลข้ามโปรเซส ไม่ได้เพิ่มกำลัง GPU; ระบุผลตรวจอิสระและข้อจำกัดไว้แล้ว ไม่แจก Spacetime
