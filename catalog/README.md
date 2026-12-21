# CMR Capability Catalogue R2 · แคตตาล็อก CMR R2

**One PNG, one runnable capability.** Assemble and run each approved offline capsule independently.

**หนึ่งภาพต่อหนึ่งฟังก์ชัน** ประกอบและรันแต่ละชุดออฟไลน์ได้แยกกัน

### Z3 / SMT-LIB 2

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-Z3-SMT2-R2.png"><img src="CMR-CAP-Z3-SMT2-R2.png" alt="Z3 / SMT-LIB 2 — original runnable PNG" width="640"><br><strong>Download PNG to build and run · โหลด PNG ไปประกอบแล้วรัน</strong></a>

| English | ไทย |
| --- | --- |
| Original formal model; real Z3 returned UNSAT for all five forbidden claims, with a SAT positive control. | ใช้โมเดลจริง Z3 ให้ UNSAT 5 กรณีที่ต้องบล็อก และ SAT ในกรณีควบคุมที่อนุญาต |

### AIMO Shard Solver

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-AIMO-SHARD-R2.png"><img src="CMR-CAP-AIMO-SHARD-R2.png" alt="AIMO Shard Solver — original runnable PNG" width="640"><br><strong>Download PNG to build and run · โหลด PNG ไปประกอบแล้วรัน</strong></a>

| English | ไทย |
| --- | --- |
| Original TypeScript shard core; QUBO and Ising golden fixtures pass. Hosted and native services not tested. | ใช้แกน TypeScript จริง ผ่านชุดทดสอบ QUBO และ Ising ไม่อ้างว่าบริการ Hosted หรือ Native ผ่าน |

### QUBO

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-QUBO-R2.png"><img src="CMR-CAP-QUBO-R2.png" alt="QUBO — original runnable PNG" width="640"><br><strong>Download PNG to build and run · โหลด PNG ไปประกอบแล้วรัน</strong></a>

| English | ไทย |
| --- | --- |
| Original exact-solver path reproduced the expected minimum −3 across 8 assignments. | ใช้แกนเดิมคำนวณครบ 8 แบบ ได้ค่าต่ำสุด −3 ตรงกับชุดทดสอบ |

### Ising

<a href="https://github.com/tdealer01-crypto/DSG-CMR-Execution-Runtime/raw/refs/heads/main/catalog/CMR-CAP-ISING-R2.png"><img src="CMR-CAP-ISING-R2.png" alt="Ising — original runnable PNG" width="640"><br><strong>Download PNG to build and run · โหลด PNG ไปประกอบแล้วรัน</strong></a>

| English | ไทย |
| --- | --- |
| Original exact-solver path reproduced the expected minimum −8 across 8 spin assignments. | ใช้แกนเดิมคำนวณครบ 8 สถานะ ได้ค่าต่ำสุด −8 ตรงกับชุดทดสอบ |

## Verified scope · ขอบเขตผลทดสอบ

**R2 uses exact source files from the approved offline computation slice.** Each PNG was decoded, verified byte for byte, and run again in a fresh local process. The Z3 runner normalizes only the unsupported logic declaration; the source SMT2 assertions are unchanged.

**R2 ใช้ไฟล์ซอร์สจริงเฉพาะส่วนคำนวณออฟไลน์ที่ได้รับอนุมัติ** ทั้งสี่ PNG ประกอบได้ตรงทุกไบต์และรันซ้ำจากโปรเซสใหม่ผ่าน ส่วนตัวรัน Z3 ปรับเฉพาะชื่อ Logic ที่ตัวแปลไม่รองรับ ไม่ได้แก้เงื่อนไขในโมเดล SMT2

These are isolated local packages, not a release of Spacetime, a hosted or native AIMO service, credentials, private configuration, or production infrastructure. The four capsules contain the scoped noncommercial license. The four R2 capsules are separate from the R9 offline prototype; each has its own payload and scope.

ชุดนี้ไม่รวม Spacetime, ค่าลับ, การตั้งค่าส่วนตัว หรือบริการ Production และไม่ได้รับรอง Hosted/Native AIMO แต่ละภาพมีไลเซนส์ไม่ใช้เชิงพาณิชย์กำกับอยู่ในชุด ไม่ได้เปลี่ยนภาพ R9

Download the original PNG, assemble its ZIP with a DSGCMR01 decoder, and follow the included instructions. Solver capsules use Node 24; the formal checks use Python with an installed libz3.
