# CMR Capability Catalogue · แคตตาล็อกความสามารถ

**One function per PNG.** Recover and run each capsule independently. These are standalone public offline examples using synthetic data, not plugins installed in R9.

**หนึ่งภาพต่อหนึ่งฟังก์ชัน** กู้ซอร์สและทดสอบแต่ละภาพได้แยกกัน ทุกภาพเป็นตัวอย่างออฟไลน์ด้วยข้อมูลสังเคราะห์ ไม่ได้ติดตั้งเพิ่มใน R9

### Z3 / SMT-LIB 2

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-Z3-SMT2-R1.png"><img src="CMR-CAP-Z3-SMT2-R1.png" alt="Z3 / SMT-LIB 2 capsule — download PNG" width="640"><br><strong>Download original PNG · ดาวน์โหลด PNG ต้นฉบับ</strong></a>

| English | ไทย |
| --- | --- |
| Real Z3: authorized case SAT; denied and missing evidence UNSAT. | ใช้ Z3 จริง: กรณีอนุญาต SAT กรณีปฏิเสธหรือหลักฐานขาด UNSAT |

### AIMO Preflight

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-AIMO-PREFLIGHT-R1.png"><img src="CMR-CAP-AIMO-PREFLIGHT-R1.png" alt="AIMO Preflight capsule — download PNG" width="640"><br><strong>Download original PNG · ดาวน์โหลด PNG ต้นฉบับ</strong></a>

| English | ไทย |
| --- | --- |
| Synthetic pool input and exact reference ranking passed. Native AIMO not verified. | ตรวจข้อมูลตัวอย่างกับอันดับที่คำนวณแบบแม่นตรงผ่าน ยังไม่ยืนยัน Native AIMO |

### QUBO

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-QUBO-R1.png"><img src="CMR-CAP-QUBO-R1.png" alt="QUBO capsule — download PNG" width="640"><br><strong>Download original PNG · ดาวน์โหลด PNG ต้นฉบับ</strong></a>

| English | ไทย |
| --- | --- |
| Classical exhaustive search of all 8 assignments; minimum −3. | ลองครบ 8 แบบบนเครื่องปกติ ค่าต่ำสุด −3 ไม่ใช่ควอนตัม |

### Ising

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-ISING-R1.png"><img src="CMR-CAP-ISING-R1.png" alt="Ising capsule — download PNG" width="640"><br><strong>Download original PNG · ดาวน์โหลด PNG ต้นฉบับ</strong></a>

| English | ไทย |
| --- | --- |
| All 8 spin energies match the QUBO representation after exact scaling. | พลังงานครบ 8 สถานะตรงกับ QUBO หลังปรับสเกลแบบแม่นตรง ไม่ใช้ QPU |

## Recovery and evidence · กู้ไฟล์และตรวจหลักฐาน

| English | ไทย |
| --- | --- |
| Download the original PNG, not a screenshot or preview copy. Use a DSGCMR01 decoder; the recovered ZIP contains instructions, source, the test fixture, license, manifest and evidence. | โหลด PNG ต้นฉบับ ไม่ใช้ภาพแคปหรือรูปพรีวิว ใช้ตัวถอด DSGCMR01 เพื่อกู้ ZIP ข้างในมีคู่มือ ซอร์ส ข้อมูลทดสอบ ใบอนุญาต manifest และหลักฐาน |
| [SHA-256 checksums](SHA256SUMS.txt) and [test observations](evidence.json): all four restored byte-for-byte and produced the same output in a fresh local process. | [ค่า SHA‑256](SHA256SUMS.txt) และ [ผลทดสอบ](evidence.json): ทั้งสี่ภาพกู้ได้ตรงทุกไบต์ และโปรเซสใหม่ให้ผลตรงเดิม |
| Spacetime runtime, connectors, configuration, credentials, production access, and private AIMO source are **not distributed**. No cloud dispatch, native AIMO run, or quantum hardware is claimed. | **ไม่แจก** Spacetime Runtime, ตัวเชื่อม, การตั้งค่า, ข้อมูลเข้าระบบ, สิทธิ์ Production หรือซอร์ส AIMO ส่วนตัว ไม่ได้สั่งงานคลาวด์ รัน Native AIMO หรือใช้เครื่องควอนตัม |
| Public examples are for noncommercial use under the included license. The R9 archive and DOI are unchanged. | ตัวอย่างสาธารณะใช้แบบไม่เชิงพาณิชย์ตามใบอนุญาตที่แนบ ไม่ได้แก้ไฟล์ R9 หรือ DOI เดิม |
