import hashlib
import json
import pathlib

lines = pathlib.Path("merkle-checkpoints.jsonl").read_text().strip().splitlines()
prev = "0" * 64
for idx, line in enumerate(lines, 1):
    obj = json.loads(line)
    assert obj["prev_checkpoint_hash"] == prev, f"Chain break at line {idx}"
    prev = hashlib.sha256(line.encode()).hexdigest()
print(f"HASH_CHAIN_VALID: {len(lines)} checkpoints verified | latest_root={obj['merkle_root']} | leaves={obj['leaf_count']}")
