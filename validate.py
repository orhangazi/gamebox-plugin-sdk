"""Validate a manifest without running any code from the plugin."""
import json
from pathlib import Path
import sys
from jsonschema import Draft202012Validator

root = Path(__file__).resolve().parent
schema = json.loads((root / "manifest.schema.json").read_text(encoding="utf-8-sig"))
validator = Draft202012Validator(schema)


def validate(data):
    validator.validate(data)
    caps = set(data["capabilities"])
    if caps.intersection({"pauseDownload", "resumeDownload", "downloadProgress", "cancelDownload"}) and "install" not in caps:
        raise ValueError("Download control requires install")
    if "pauseDownload" in caps and "resumeDownload" not in caps:
        raise ValueError("pauseDownload requires resumeDownload")


if __name__ == "__main__":
    for path in sys.argv[1:] or [root / "example.json"]:
        validate(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(f"OK {path}")
