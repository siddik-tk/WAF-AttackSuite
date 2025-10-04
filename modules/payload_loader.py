import json
from pathlib import Path

class payload_load_error(Exception):
    pass

def load_payload_file(path: str):
    p = Path(path)

    if not p.exists():
        raise payload_load_error("file not found here")

    try:
        data = json.load(p.open("r", encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise payload_load_error("[x] json error occured!")

    if not isinstance(data["items"],list):
        raise payload_load_error("items should be a list")

    for i in ("name","category","items"):
        if i not in data:
            raise payload_load_error(f"the {i} key not found ")

    for i,item in enumerate(data["items"],1):
        if "label" not in item or "value" not in item:
            raise payload_load_error(f"the item #{i} does not contain value or label")

    return data

def load_items(path: str):
    data = load_payload_file(path)
    return data["items"]

if __name__ == "__main__":
    print("loading payloads ...")
    for f in ("payloads/xss.json", "payloads/sqli.json", "payloads/lfi.json"):
        data = load_payload_file(f)
        print(f" \n the category is {data["name"]} \n")
        for item in data["items"]:
            label = item["label"]
            value = item["value"]
            print(f" - {label:20s} -> {value}")