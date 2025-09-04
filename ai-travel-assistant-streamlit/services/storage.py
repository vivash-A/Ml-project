import json, os, datetime, uuid
from typing import Dict, Any, List

STORAGE_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "storage.json")
os.makedirs(os.path.dirname(STORAGE_PATH), exist_ok=True)

def _read() -> Dict[str, Any]:
    if not os.path.exists(STORAGE_PATH):
        return {"bookings": [], "users": []}
    with open(STORAGE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def _write(data: Dict[str, Any]):
    with open(STORAGE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def list_bookings(user: str = None) -> List[Dict[str, Any]]:
    data = _read()
    if user:
        return [b for b in data["bookings"] if b.get("user")==user]
    return data["bookings"]

def add_booking(b: Dict[str, Any]) -> Dict[str, Any]:
    data = _read()
    b = dict(b)
    b.setdefault("id", str(uuid.uuid4())[:8])
    b.setdefault("status", "CONFIRMED")
    b.setdefault("created_at", datetime.datetime.now().isoformat(timespec="seconds"))
    data["bookings"].append(b)
    _write(data)
    return b

def cancel_booking(booking_id: str, reason: str = "") -> bool:
    data = _read()
    found = False
    for b in data["bookings"]:
        if b["id"] == booking_id:
            b["status"] = "CANCELLED"
            if reason:
                b["cancel_reason"] = reason
            b["cancelled_at"] = datetime.datetime.now().isoformat(timespec="seconds")
            found = True
            break
    if found:
        _write(data)
    return found
