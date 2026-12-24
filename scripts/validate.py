import hashlib
import json
from pathlib import Path
import struct

expected = {
    "bio-leak-sensor-card.js": "ffac44fe6a9f4fefb38cb29fb7025d8fae6227c5",
    "assets/bio-leak-dry.webp": "16a619b881e5acc453134c5d51f8aac5908b54b2",
    "assets/bio-leak-wet.webp": "b1d2925c50c5d5b665c621bd6f8a367b93bd6f7d",
    "assets/bio-leak-offline.webp": "a7d5c17323413327c161e67fae739105ec72394f",
    "assets/bio-leak-three-states.webp": "514f20af024c896b10e57de63d2dcdb1c7a9dc9d",
}
for path, sha in expected.items():
    data = Path(path).read_bytes()
    actual = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    assert actual == sha, f"Protected file changed: {path}: {actual}"
    if path.endswith(".webp"):
        assert data[:4] == b"RIFF" and data[8:12] == b"WEBP", path
        assert struct.unpack_from("<I", data, 4)[0] + 8 == len(data), path
    print("OK", path, hashlib.sha256(data).hexdigest())
manifest = json.loads(Path("hacs.json").read_text(encoding="utf-8"))
assert manifest["name"] == "BIO LEAK SENSOR"
assert manifest["content_in_root"] is True
assert manifest["filename"] == "bio-leak-sensor-card.js"
assert Path(manifest["filename"]).is_file()
print("Manifest OK")
