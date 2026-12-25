# CMR Tensor Workstation — historical signed-seed issuer fingerprint

Published on 25 December 2026 with the repository owner's authorization.

This is an independent, owner-controlled reference for the public key used in the **CMR Tensor Workstation R2 signed seed (18 blocks)**. It is not a new signature, a certificate of key custody, or the signing key declaration for the separate R9 PNG release.

- Algorithm: ECDSA P-256 / SHA-256.
- Public key encoding: DER SubjectPublicKeyInfo (SPKI).
- SHA-256 fingerprint (lowercase hex):

```text
5c503b235043a7ef9c2de1011eb547ae01e1fcc37df0678b7281375ca0a370a4
```

- Signed seed manifest SHA-256: `9408c16ee2ad9c1aa70ad9423a1fc0fb75495181b06fdd0ec02b1d9b5cc326be`
- Seed chain tip: `d61a90d78e457231d7bfc2d74aff5ce072e0509ff3b6274a14b99ba7f81277c5`
- Height: 18.
- [Published verification report](https://dsg-cmr-agent-production.amplify.app/tensor/verification.json)
- [Release binding and public evidence index](https://dsg-cmr-agent-production.amplify.app/tensor/anchor2-index.json)
- [Historical seed anchor (Solana Devnet)](https://explorer.solana.com/tx/3L11hhDuDr1PXpjjEdUiUrZ6qZ7NxfY1mdxw7D4J5nsmxyMPaZA1Btczxm1R3ZFcRAze4vEtUVqrppYsEEQvbRDh?cluster=devnet)
- [Historical release binding anchor (Solana Devnet)](https://explorer.solana.com/tx/4AEx8LdzcuaMqAcpbQhZ9aod9qFXu4jsgPVm9gXGN9DFQzE5vJQ4H1CUiXomXLsCt4Si7d1c7bQZggeE5SWf7zUr?cluster=devnet)

## Verification and limits

Compare the SHA-256 fingerprint of the report's SPKI public key bytes against the pin above, and verify the ECDSA signature over the canonical signed seed manifest. A match establishes the published reference's consistency; it does not establish exclusive control of the private key. The Devnet transaction fee payer was a separate test account; it is not the issuer identity. This historical pin is not authorization for future signing, minting, transfers, Mainnet activity, or production operation. Private-key custody and continued signing authorization are not attested by this publication. If a replacement or revocation is required, preserve this historical file and publish a separately dated, versioned key-status record.

## ภาษาไทย

ประกาศนี้เป็นข้อมูลอ้างอิงสาธารณะของ Public Key ที่ใช้ตรวจลายเซ็น Seed Chain 18 บล็อกของ CMR Tensor Workstation R2 เท่านั้น ไม่ใช่การรับรองว่าคีย์ลับอยู่ภายใต้การควบคุมเฉพาะของเจ้าของ หรือการประกาศคีย์สำหรับ R9 PNG รุ่นอื่น ไม่ใช่การรับรองความพร้อมทั้งระบบ ไม่อนุญาต mint, โอนเหรียญ หรือ Mainnet และไม่มีการเปิดเผยคีย์ลับในเอกสารนี้

สถานะ: **Historical public fingerprint published; ongoing key custody NOT VERIFIED.**
