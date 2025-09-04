import streamlit as st
import pandas as pd
from services import storage, catalog, intents

st.set_page_config(page_title="AI Travel Assistant", page_icon="✈️", layout="wide")

st.title("✈️ AI Travel Assistant")
st.caption("Local demo: book flights/hotels • cancel bookings • FAQs")

# User identity (for demo persistence)
with st.sidebar:
    st.header("Profile")
    user = st.text_input("Your name", value="Guest")
    st.markdown("---")
    st.write("Quick Links")
    st.page_link("app.py", label="🏠 Home", icon="🏠")

# Tabs for structured navigation
tab_chat, tab_flights, tab_hotels, tab_bookings, tab_faq = st.tabs(
    ["Chat", "Flights", "Hotels", "Bookings", "FAQs"]
)

# ----------------------
# Chat Tab
# ----------------------
with tab_chat:
    st.subheader("Chat with the Assistant")
    st.markdown("Try: *book flight*, *book hotel*, *cancel*, *my bookings*, *faq*")
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    prompt = st.chat_input("Type here...")
    if prompt:
        st.session_state.messages.append({"role":"user","content":prompt})
        intent = intents.detect_intent(prompt)

        def respond(text):
            st.session_state.messages.append({"role":"assistant","content":text})
            with st.chat_message("assistant"):
                st.markdown(text)

        if intent == "book_flight":
            respond("Sure! Go to the **Flights** tab to search and book. I'll keep your details saved under your name.")
        elif intent == "book_hotel":
            respond("Happy to help! Open the **Hotels** tab to find rooms and confirm a booking.")
        elif intent == "cancel":
            respond("To cancel, go to **Bookings** → enter a Booking ID → **Cancel**.")
        elif intent == "faq":
            respond("Jump to the **FAQs** tab for common questions and tips.")
        elif intent == "list":
            bookings = storage.list_bookings(user=user)
            if not bookings:
                respond("You have no bookings yet.")
            else:
                df = pd.DataFrame(bookings)
                respond("Here are your bookings. Visit the **Bookings** tab to manage them.")
                st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            respond("I can help with flights, hotels, cancellations, and FAQs. Try typing **book flight** or **book hotel**.")

# ----------------------
# Flights Tab
# ----------------------
with tab_flights:
    st.subheader("Search Flights")
    c1, c2, c3, c4 = st.columns([1,1,1,1])
    with c1:
        origin = st.text_input("From (IATA)", "DEL")
    with c2:
        dest = st.text_input("To (IATA)", "BOM")
    with c3:
        date = st.text_input("Date (YYYY-MM-DD)", "")
    with c4:
        st.write(" ")
        do_search = st.button("Search")

    if do_search:
        flights = catalog.search_flights(origin, dest, date)
        if flights:
            df = pd.DataFrame(flights)
            st.dataframe(df, use_container_width=True, hide_index=True)
            sel = st.selectbox("Select Flight ID to book", [f["id"] for f in flights])
            pax_name = st.text_input("Passenger Name", value=user)
            if st.button("Book Flight"):
                fl = catalog.get_flight(sel)
                b = storage.add_booking({
                    "user": user,
                    "type": "FLIGHT",
                    "reference": sel,
                    "title": f'{fl.get("airline")} {fl.get("origin")}-{fl.get("destination")} on {fl.get("date")}',
                    "pax_name": pax_name,
                    "price": fl.get("price")
                })
                st.success(f"Flight booked! Booking ID: **{b['id']}**")
        else:
            st.info("No flights found. Try changing filters.")

# ----------------------
# Hotels Tab
# ----------------------
with tab_hotels:
    st.subheader("Search Hotels")
    c1, c2, c3 = st.columns([1,1,1])
    with c1:
        city = st.text_input("City", "Goa")
    with c2:
        min_stars = st.number_input("Min Stars", 0, 5, 3)
    with c3:
        max_price = st.number_input("Max Price/Night", 1000, 100000, 7000, step=500)
    if st.button("Find Hotels"):
        hotels = catalog.search_hotels(city, min_stars, max_price)
        if hotels:
            df = pd.DataFrame(hotels)
            st.dataframe(df, use_container_width=True, hide_index=True)
            sel = st.selectbox("Select Hotel ID to book", [h["id"] for h in hotels])
            guest_name = st.text_input("Guest Name", value=user, key="guest_name_hotel")
            nights = st.number_input("Nights", 1, 30, 2)
            if st.button("Book Hotel"):
                h = catalog.get_hotel(sel)
                total = nights * h.get("price_per_night", 0)
                b = storage.add_booking({
                    "user": user,
                    "type": "HOTEL",
                    "reference": sel,
                    "title": f'{h.get("name")} ({h.get("city")}) — {nights} nights',
                    "guest_name": guest_name,
                    "price": total
                })
                st.success(f"Hotel booked! Booking ID: **{b['id']}** (Total ₹{total})")
        else:
            st.info("No hotels found. Adjust filters and try again.")

# ----------------------
# Bookings Tab
# ----------------------
with tab_bookings:
    st.subheader("Your Bookings")
    bookings = storage.list_bookings(user=user)
    if bookings:
        df = pd.DataFrame(bookings)
        st.dataframe(df, use_container_width=True, hide_index=True)
        bid = st.text_input("Enter Booking ID to cancel")
        reason = st.text_input("Reason (optional)")
        if st.button("Cancel Booking"):
            if storage.cancel_booking(bid, reason):
                st.success("Booking cancelled.")
            else:
                st.error("Booking ID not found.")
    else:
        st.info("You have no bookings yet.")

# ----------------------
# FAQs Tab
# ----------------------
with tab_faq:
    st.subheader("Frequently Asked Questions")
    faqs = [
        ("Can I use real payment gateways here?",
         "This is a local demo with mock data. No real payments or external APIs."),
        ("Where is my data stored?",
         "Locally in `data/storage.json` within the project folder."),
        ("Can I add more flights/hotels?",
         "Yes. Edit `data/catalog.json` to extend the demo catalog."),
        ("How do I cancel a booking?",
         "Go to the **Bookings** tab, enter your Booking ID, and click **Cancel Booking**."),
        ("Can multiple users test this?",
         "Yes. Use different names in the sidebar to keep bookings separated.")
    ]
    for q, a in faqs:
        with st.expander(q, expanded=False):
            st.write(a)

st.markdown("---")
st.caption("Built with Streamlit • Demo only • No external services")
