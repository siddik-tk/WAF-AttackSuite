import json
from pathlib import Path


class PayloadLoadError(Exception):
    pass


def load_payload_file(path: str) -> dict:
    p = Path(path)
    if not p.exists():
        raise PayloadLoadError(f"Payload file not found: {path}")

    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise PayloadLoadError(f"JSON parse error in {path}: {e}")

    for key in ("name", "category", "items"):
        if key not in data:
            raise PayloadLoadError(f"Missing required key '{key}' in {path}")

    if not isinstance(data["items"], list):
        raise PayloadLoadError(f"'items' must be a list in {path}")

    for i, item in enumerate(data["items"], 1):
        if "label" not in item or "value" not in item:
            raise PayloadLoadError(f"Item #{i} missing 'label' or 'value' in {path}")

    return data


def load_items(path: str) -> list:
    return load_payload_file(path)["items"]


if __name__ == "__main__":
    for f in ("payloads/xss.json", "payloads/sqli.json", "payloads/lfi.json"):
        data = load_payload_file(f)
        print(f"\n[{data['category'].upper()}] {data['name']} — {len(data['items'])} payloads")
        for item in data["items"]:
            print(f"  - {item['label']:25s} -> {item['value']}")
