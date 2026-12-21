<div align="center">

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/artifacts/CMR-BYBY-R9-OFFICIAL-MASTER.png"><img src="artifacts/CMR-BYBY-R9-OFFICIAL-MASTER.png" alt="CMR BYBY R9 original source-capsule PNG" width="260" height="260"><br><strong>Download the original CMR R9 PNG · ดาวน์โหลด PNG ต้นฉบับ</strong></a>

</div>

# DSG CMR · Build a runnable capability from a PNG

**One PNG. One runnable capability. Decode it, verify it, and run it locally.**  
**PNG หนึ่งรูป ประกอบเป็นชุดที่รันได้ แกะจากภาพ ตรวจความครบ แล้วสั่งรันในเครื่อง**

[Capability Catalogue · แคตตาล็อก PNG รายฟังก์ชัน](catalog/) — separate offline examples; the R9 download above is unchanged. / ตัวอย่างออฟไลน์แยกชุด ไม่เปลี่ยนไฟล์ดาวน์โหลด R9 ด้านบน

| English | ไทย |
| --- | --- |
| **The image is the package input.** Its pixels carry the components needed to assemble the local package, including runnable code and test fixtures. A compatible decoder reconstructs it; opening the picture alone does not run anything. | **ใช้ภาพเป็นต้นทางของการประกอบ** พิกเซลบรรจุส่วนประกอบของชุดรัน รวมทั้งโค้ดและข้อมูลทดสอบ ใช้ตัวถอดที่รองรับเพื่อประกอบชุดกลับมา การเปิดดูรูปอย่างเดียวไม่ได้รันโปรแกรม |
| **Run once, reopen the same result.** A completed local job can be reopened after restarting the process, with the same Job ID and without executing it again. | **รันครั้งเดียว เปิดผลเดิมได้** แม้เริ่มโปรเซสใหม่ ก็เปิดงานที่เสร็จแล้วด้วย Job ID เดิมได้โดยไม่รันซ้ำ |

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

## From PNG to a runnable package · จากภาพไปถึงชุดที่รันได้

| English | ไทย |
| --- | --- |
| **Download → assemble → verify → run.** Save the original PNG, use a **DSGCMR01** decoder to assemble the package, then verify and inspect it before running it locally with the required dependencies. Do not use a screenshot, resized image or JPEG. | **โหลดรูป → ประกอบชุด → ตรวจ → สั่งรัน** ใช้ PNG ต้นฉบับกับตัวถอด **DSGCMR01** เพื่อประกอบชุด ตรวจและอ่านก่อนสั่งรันในเครื่องที่มีส่วนประกอบตามคู่มือ อย่าใช้ภาพแคป รูปย่อ หรือ JPEG |

## Verification and license · ผลตรวจและสิทธิ์ใช้งาน

| English | ไทย |
| --- | --- |
| **Verified:** 13 files recovered byte for byte, 12/12 manifest checks, and 7/7 offline tests. The PNG signature matched the supplied public key; confirm the key owner independently. Live networking and production readiness are not verified. | **ผลตรวจ:** กู้ตรงต้นฉบับ 13 ไฟล์ ตรวจ manifest ผ่าน 12/12 และเทสต์ออฟไลน์ผ่าน 7/7 ลายเซ็น PNG ตรงกับกุญแจสาธารณะที่ให้มา แต่ต้องยืนยันเจ้าของกุญแจแยกต่างหาก ยังไม่ยืนยันการรันผ่านเครือข่ายจริงหรือความพร้อม Production |
| **Commercial use requires prior written permission.** Personal, educational, and noncommercial research use are permitted under the license terms. CMR is separate from DSG ONE. | **ใช้เชิงพาณิชย์ต้องขออนุญาตเป็นลายลักษณ์อักษรก่อน** ใช้ส่วนตัว เพื่อการศึกษา และวิจัยที่ไม่ใช่เชิงพาณิชย์ได้ตามเงื่อนไข CMR เป็นคนละโปรเจกต์กับ DSG ONE |

The GitHub download surface contains only the five recoverable PNGs. README, license and citation are documentation; versioned archives remain in Zenodo.  
หน้าโหลดบน GitHub มีเฉพาะ PNG ที่กู้ได้ทั้ง 5 รูป ส่วน README ใบอนุญาต และข้อมูลอ้างอิงเป็นเอกสาร ชุดเก็บถาวรแต่ละรุ่นยังอยู่ใน Zenodo
