# DSG Mobile R25 · กู้คิวจำลองจาก PNG

[เปิดไฟล์ HTML เพื่อดาวน์โหลด](DSG-R25.html) · [PNG ROM](DSG-R25.png) · [คิวตัวอย่าง](DSG-R25-Queue.png) · [ผลทดสอบ](DSG-R25-Evidence.json) · [SHA-256](SHA256SUMS)

## วิธีทดลอง

1. ดาวน์โหลดไฟล์ต้นฉบับด้วย Download raw file แล้วเปิด HTML ในเบราว์เซอร์ที่รองรับ Web Crypto และ Canvas โดย HTML มี ROM ฝังอยู่แล้ว
2. ใน APK Lab เลือก APK ที่ได้รับอนุญาตให้ทดสอบ สำหรับคิวตัวอย่างใช้ Appium ApiDemos ตามค่า SHA-256 ด้านล่าง เลือก AlarmController แล้วกด **เปิด Activity ที่เลือก**
3. เริ่มคิวใหม่ด้วย One Shot Alarm และ Start Repeating Alarm กด **เดินเวลา 15 วินาที** แล้ว **พักคิว** และ **บันทึกคิว PNG** เก็บไฟล์เดิมโดยไม่บีบอัดหรือแปลงรูป
4. ปิดแล้วเปิด HTML ใหม่ เลือก APK และ Activity เดิม กด **กู้คิว PNG** แล้วเลือกไฟล์คิว ไม่ใช่ ROM หากใช้คิวตัวอย่าง ให้เริ่มจากขั้นนี้หลังเปิด AlarmController
5. คิวตัวอย่างเริ่มที่วินาที 15 ทำแล้ว 1 รายการ กด **ทำต่อ** แล้วเดินเวลาอีกสามครั้ง ที่วินาที 60 ควรแสดงว่าทำแล้ว 5 รายการ มีสองเหตุการณ์ตรงกันที่วินาที 30

ถ้าขึ้น BLOCK ให้ตรวจรุ่นไฟล์ ค่าแฮช APK และ Activity ก่อน หากไม่ตรงให้เริ่มคิวใหม่ หลีกเลี่ยงการกู้ทับคิวที่ยังไม่ได้บันทึก

## Reproduction and scope

Download the original HTML and open APK Lab. Load the matching authorized ApiDemos APK and select AlarmController. Restore the queue PNG, resume and advance three 15-second steps. The expected cumulative count is five. The ROM contains a different sample APK. The external test APK is not distributed here.

Required external APK SHA-256

```text
a9eecf37b26cd084855c530db81c2bb1b91f4c1b095a04f47aa7c20e2791f686
```

Run `sha256sum -c SHA256SUMS` from this directory. Inspect `recovery.full` against `recovery.first` followed by `recovery.tail`. The two Node processes used the HTML PNG codec with a Pillow canvas adapter. Both paths yielded events at 15, 30, 30, 45 and 60 seconds. Four invalid states were rejected. The cooperative FIFO check used synthetic callbacks. The DEX audit recorded 149/254 activities and 57/112 clicks without interpreter errors. 55 clicks remain blocked.

The checkpoint stores the alarm queue, virtual time, pause flag and count. It does not restore the entire VM, RAM or live threads. No Android reboot, native alarm delivery, ART, store installation or production deployment was verified. Checksums test consistency, not publisher identity. This experiment is separate from DSG ONE production and CMR benchmark results.
