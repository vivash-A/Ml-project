import json, os
from typing import List, Dict, Any

CATALOG_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "catalog.json")

def load_catalog() -> Dict[str, Any]:
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def search_flights(origin: str = "", destination: str = "", date: str = "") -> List[Dict[str, Any]]:
    cat = load_catalog()
    flights = cat.get("flights", [])
    def ok(f):
        return (origin.upper() in [f["origin"], ""] if origin else True) and                (destination.upper() in [f["destination"], ""] if destination else True) and                (date == f["date"] if date else True)
    return [f for f in flights if ok(f)]

def search_hotels(city: str = "", min_stars: int = 0, max_price: int = 10**9) -> List[Dict[str, Any]]:
    cat = load_catalog()
    hotels = cat.get("hotels", [])
    res = []
    for h in hotels:
        if city and city.lower() not in h["city"].lower():
            continue
        if h["stars"] < min_stars:
            continue
        if h["price_per_night"] > max_price:
            continue
        res.append(h)
    return res

def get_flight(fid: str) -> Dict[str, Any]:
    for f in load_catalog().get("flights", []):
        if f["id"] == fid:
            return f
    return {}

def get_hotel(hid: str) -> Dict[str, Any]:
    for h in load_catalog().get("hotels", []):
        if h["id"] == hid:
            return h
    return {}
