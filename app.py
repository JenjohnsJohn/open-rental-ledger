import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False, sort_keys=True)
    os.replace(file.name, path)


def run(folder, command):
    state = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(state, data)
        return data
    data = json.loads(state.read_text(encoding="utf-8")) if state.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(state, data)
    return output
STATE = "open-rental-ledger.json"

def handle(data, action, *args):
    events = data.setdefault("events", {})
    if action == "balance" and len(args) == 1:
        unit = args[0]
        return sum(event["amount"] for event in events.values() if event["unit"] == unit)
    if action not in {"charge", "pay"} or len(args) != 3:
        raise ValueError("invalid command")
    key, unit, raw = args
    amount = int(raw)
    if not key or not unit or amount <= 0:
        raise ValueError("invalid entry")
    value = {"unit":unit, "amount": amount if action == "charge" else -amount}
    if key in events and events[key] != value:
        raise ValueError("conflicting replay")
    events[key] = value
    return value


if __name__ == "__main__":
    print("open-rental-ledger")
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError) as error:
            print("Check input or local data:", type(error).__name__)
