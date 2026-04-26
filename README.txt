# 🤖 AI-Powered Talent Scouting & Engagement Agent

## 📌 Overview

Recruiters spend significant time manually screening resumes and assessing candidate interest.
This project presents an **AI-powered Talent Scouting & Engagement Agent** that automates the entire process.

The system takes a **Job Description (JD)** as input, evaluates candidate profiles, simulates engagement, and produces a **ranked shortlist** based on:

* ✅ Match Score (skill alignment)
* 💬 Interest Score (candidate willingness)

---

## 🚀 Key Features

### 🔹 1. Job Description Parsing

* Extracts relevant technical skills from JD
* Uses rule-based NLP approach

### 🔹 2. Candidate Matching

* Compares JD skills with candidate skills
* Calculates **Match Score**
* Provides clear explanation of:

  * Matched skills
  * Missing skills

### 🔹 3. AI Engagement Simulation

* Simulates recruiter-candidate interaction
* Determines:

  * Interest level
  * Expected salary
  * Availability

### 🔹 4. Interest Scoring

* Converts engagement responses into numerical score

### 🔹 5. Candidate Ranking

* Combines:

  * Match Score (70%)
  * Interest Score (30%)
* Produces final ranked list

### 🔹 6. Dynamic Filtering

Recruiters can filter candidates by:

* 📍 Location
* 💰 Salary
* ⏱ Availability

### 🔹 7. Explainability (Unique Feature 🔥)

* Shows **why a candidate is selected or rejected**
* Provides:

  * Missing skills
  * Suitability level (Strong / Moderate / Low fit)

---

## 🧠 AI Agent Workflow

```
User Input (Job Description)
        ↓
Skill Extraction Module
        ↓
Candidate Database (CSV)
        ↓
Matching Engine
        ↓
Engagement Agent
        ↓
Scoring Engine
        ↓
Ranking System
        ↓
Streamlit UI Output
```

---

## 🛠️ Tech Stack

* Python 🐍
* Streamlit 🎨
* Pandas 📊

---

## 📂 Project Structure

```
talent_scout_agent/
│
├── app.py              # Streamlit UI
├── utils.py            # Agent logic
├── candidates.csv      # Candidate dataset
├── README.md           # Documentation
```

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install pandas streamlit
```

### 2. Run the app

```
streamlit run app.py
```

---

## 📊 Sample Input

```
Looking for Python Machine Learning engineer with SQL skills
```

---

## 📈 Sample Output

* Extracted skills
* Candidate match score
* Engagement decision
* Interest score
* Final ranked candidates
* Selection feedback

---

## 🎯 Unique Highlights

* ✔ End-to-end AI agent pipeline
* ✔ Explainable decision-making
* ✔ Realistic candidate simulation
* ✔ Scalable dataset (50+ candidates)
* ✔ Interactive UI with filters
* ✔ Feedback system for rejected candidates

---

## 🎬 Demo

(Attach your demo video link here)

---

## 🏁 Conclusion

This project demonstrates how an AI agent can:

* Automate recruitment workflows
* Reduce manual effort
* Provide intelligent, explainable hiring decisions

It is designed to be **scalable, practical, and recruiter-friendly**.

---

## 📧 Contact

For queries or collaboration, feel free to reach out.
