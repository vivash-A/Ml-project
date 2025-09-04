import re
from typing import Literal

Intent = Literal["book_flight","book_hotel","cancel","faq","list","unknown"]

def detect_intent(text: str) -> Intent:
    t = text.lower().strip()
    if any(k in t for k in ["book flight", "flight ticket", "fly from", "search flights"]):
        return "book_flight"
    if any(k in t for k in ["book hotel", "hotel room", "stay in", "search hotels"]):
        return "book_hotel"
    if any(k in t for k in ["cancel", "cancellation"]):
        return "cancel"
    if any(k in t for k in ["faq", "help", "how", "support"]):
        return "faq"
    if any(k in t for k in ["my bookings", "list bookings", "show bookings"]):
        return "list"
    return "unknown"
