# HogSwap — NMH Student Trading Platform

HogSwap is a campus-only site where NMH students can list items, browse what others are offering, and arrange trades. The system supports simple offers, counter-offers, and agreed meeting locations. Only **@nmhschool.org** accounts can register.

---
## Purpose
HogSwap gives students a simple way to trade items, reduce waste, and keep useful materials circulating on campus. It supports sustainable reuse, saves money, and helps students clear out items they no longer need.

---
## Features

### Browse and Search
- Feed of all active listings  
- Search by keyword or tags  
- Filter by category or tags  

### Item Pages
- Images, description, condition, and posting time  
- Suggested items based on shared tags  
- Button to make an offer (login required)

### Offers
- Students can propose trades with items, an optional message, and a meeting location  
- Offers can be accepted, declined, or revised with a counter-offer  
- A trade is marked final only after both sides confirm the meeting details  

### Accounts and Profiles
- Login and registration limited to NMH email addresses  
- Profile page with:
  - Username and email  
  - Profile picture  
  - Active listings  
  - Full trade history  

### Posting Items
- Upload an image  
- Select category and condition  
- Add title, description, and tags  
- Option to mark an item as free  

### Trade Scheduling
- Box showing item, time, location, and participants  
- Button to mark a trade as complete  

---

## Tech
- Django  
- TailwindCSS  

---

## Running the Project

```sh
git clone https://github.com/your-username/hogswap.git
cd hogswap
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

Visit:
http://127.0.0.1:8000

---
