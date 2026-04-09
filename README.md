# Event Sync Service – README

## 🚀 Overview

This project is a full-stack application that merges events from multiple sources (CRM and Calendar), resolves conflicts, and displays them in a clean UI.

---

# 🛠️ How to Run the Application

## 🔹 Backend Setup (FastAPI)

### 1. Navigate to backend folder


cd backend


### 2. Create virtual environment


python -m venv venv


### 3. Activate virtual environment

**Windows:**


venv\Scripts\activate


**Mac/Linux:**


source venv/bin/activate


### 4. Install dependencies


pip install -r requirements.txt


### 5. Run the backend server


uvicorn main:app --reload


### 6. Backend will run at:


http://127.0.0.1:8000


---

## 🔹 Frontend Setup (React)

### 1. Navigate to frontend folder


cd frontend


### 2. Install dependencies


npm install


### 3. Run the frontend


npm run dev


*(or if using CRA)*


npm start


### 4. Frontend will run at:


http://localhost:5173   (Vite)
OR
http://localhost:3000   (CRA)


---

# 🧠 Approach

1. **Data Aggregation**

   * Combined events from CRM and Calendar sources.
   * Grouped events based on time and similarity.

2. **Conflict Detection**

   * Compared fields like:

     * Location
     * Attendees
   * If mismatch → marked `conflict: true`.

3. **Data Normalization**

   * Standardized structure:

     * `id`, `title`, `start_time`, `location`, `attendees`
   * Removed duplicates (e.g., same person as email + name).

4. **Merge Logic**

   * If both sources agree → single clean event.
   * If conflict → preserved both values in `sources`.

5. **Frontend Rendering**

   * Displayed events in list/cards.
   * Highlighted conflicts visually.
   * Showed:

     * Title
     * Time
     * Location
     * Attendees
     * Source info

---

# ⚙️ Key Decisions

### 1. Conflict Handling Strategy

* Instead of overriding data, conflicts are **explicitly exposed**.
* This ensures transparency and avoids data loss.

### 2. Source Traceability

* Maintained `sources` field for every attribute.
* Helps debugging and auditability.

### 3. Deduplication Logic

* Removed duplicate attendees (name + email cases).
* Ensured clean UI display.

### 4. Backend Simplicity

* Kept logic modular and readable.
* Focused on correctness over over-engineering.

### 5. Frontend Simplicity

* Used lightweight React setup (Vite).
* Focused on clarity and usability rather than heavy UI frameworks.

---

# ⏱️ Time Spent

| Task                                        | Time     |
| ------------------------------------------- | -------- |
| Backend logic (merge + conflict resolution) | ~1 hrs |
| Data cleaning & validation                  | ~45 mins |
| Frontend setup & UI                         | ~1.5 hr    |
| Testing & fixes                             | ~30 mins |

### ✅ Total Time: ~3.5 hours

---

# 📌 If I Had More Time

* Over-aggressive Conflict Detection
* Partial Location Matching
* Improve UI (Material UI / Tailwind)
* Add unit tests for merge logic
* Add loading states
* Deploy backend + frontend

---

# ✅ Final Notes

* The solution prioritizes **clarity, correctness, and maintainability**
* Conflict transparency is a key feature
* The system is easily extendable for more data sources

---

✨ Thank you!
