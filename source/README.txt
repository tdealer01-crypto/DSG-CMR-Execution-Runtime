CMR BYBY R8 MASTER — Standalone prototype
Author: Thanawat Suparongsuwan | https://dsg.pics
Concept DOI: existing CMR DOI, identifier NOT VERIFIED; no DOI assigned here.
License: Free Noncommercial / Paid Commercial; see LICENSE.txt (draft).
Python 3.10+; Pillow needed only for PNG recovery. No owner credentials.
1. Recover ZIP from RGB PNG using recover.py or the embedded pixel format.
2. Inspect ZIP and verify manifest hashes before running; extract into new folder.
3. python -m unittest -v
4. python agent.py workspace job1 "check runtime"
5. Optional explicit network approval: python agent.py workspace job2 "read example website" --approve-network
6. Repeat same key and goal to retrieve saved result, not repeat effect.
7. Network supports HTTPS example.com only, no redirects, bounded response. Live probe failed URLError here.
8. Unknown goals blocked. No LLM, GUI, general shell or autonomous self-repair. Local evidence hashes are not signatures.
PNG format: RGB row-major bytes; DSGCMR01 (8 bytes), big-endian uint64 length, SHA256 (32 bytes), ZIP payload. Ignore trailing pixels. Preserve original file.
