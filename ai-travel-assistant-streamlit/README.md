# AI Travel Assistant (Streamlit)

A simple, local Streamlit chatbot to **search and book flights/hotels**, **cancel bookings**, and **answer FAQs** — no external APIs required.  
Ideal for demos or class projects; data is mock and stored in a local JSON file.

## Features
- Chatbot-style interface using `st.chat_input` and `st.chat_message`.
- Structured tabs for **Flights**, **Hotels**, **Bookings**, **FAQs**.
- Local storage in `data/storage.json` (auto-created).
- Sample catalog for flights & hotels with search filters.
- Book and cancel flows with unique booking IDs.
- Works entirely offline.

## Quickstart
1. **Create & activate a virtual environment** (optional but recommended).
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the app**:
   ```bash
   streamlit run app.py
   ```
4. Open the local URL (usually http://localhost:8501).

## How it works
- The chatbot uses a simple **rule-based intent router** (no online LLM).
- Data is saved in `data/storage.json` so your test bookings persist across sessions.
- Flights/Hotels are mock data seeded at startup (you can edit `data/catalog.json`).

## Project Structure
```
ai-travel-assistant-streamlit/
├─ app.py
├─ requirements.txt
├─ README.md
├─ data/
│  ├─ catalog.json         # mock flights/hotels catalog
│  └─ storage.json         # runtime bookings & users (auto-created)
└─ services/
   ├─ storage.py           # read/write storage
   ├─ catalog.py           # mock catalog helpers
   └─ intents.py           # rule-based intent detection
```
