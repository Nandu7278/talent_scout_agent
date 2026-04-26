import streamlit as st
from utils import *

st.set_page_config(page_title="AI Talent Agent", layout="wide")

st.title("🤖 AI-Powered Talent Scouting & Engagement Agent")

# Input
jd = st.text_area("📄 Enter Job Description")

# Filters
st.subheader("🔎 Filter Candidates")

temp_df = load_candidates()

locations = ["All"] + sorted(temp_df["location"].dropna().unique().tolist())
selected_location = st.selectbox("📍 Location", locations)

availability_option = st.selectbox("⏱ Availability", ["All", "yes", "no"])

salary_limit = st.slider("💰 Max Salary (LPA)", 4, 12, 10)

# Run
if st.button("🚀 Run Agent"):

    if jd.strip() == "":
        st.warning("Please enter a Job Description")
    else:

        jd_skills = extract_skills(jd)

        st.subheader("🧠 Extracted Skills")
        st.success(jd_skills)

        candidates = load_candidates()

        # Filters
        if selected_location != "All":
            candidates = candidates[candidates["location"] == selected_location]

        if availability_option != "All":
            candidates = candidates[candidates["availability"] == availability_option]

        candidates["salary_num"] = candidates["expected_salary"].str.extract(r'(\d+)').astype(int)
        candidates = candidates[candidates["salary_num"] <= salary_limit]

        if candidates.empty:
            st.warning("No candidates found")
            st.stop()

        results = []

        st.subheader("🔍 Candidate Analysis")

        for _, row in candidates.iterrows():

            eval_data = evaluate_candidate(jd_skills, row)
            match_score = eval_data["match_score"]

            response = engage_candidate(row, jd_skills)
            interest_score = calculate_interest_score(response)

            final_score = (match_score * 0.7) + (interest_score * 0.3)

            results.append({
                "name": row["name"],
                "row": row,
                "match": match_score,
                "interest": interest_score,
                "final": round(final_score, 2),
                "explanation": eval_data["explanation"],
                "response": response
            })

        # Sort
        results = sorted(results, key=lambda x: x["final"], reverse=True)

        # Display
        for i, r in enumerate(results, 1):

            st.markdown(f"## 🥇 Rank {i}: {r['name']}")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### 📌 Profile")
                st.write(f"📍 Location: {r['row']['location']}")
                st.write(f"💼 Experience: {r['row']['experience']} years")
                st.write(f"🧑‍💻 Domain: {r['row']['domain']}")
                st.write(f"📂 Project: {r['row']['projects']}")

            with col2:
                st.markdown("### 📊 Scores")

                st.write("Match Score")
                st.progress(int(r["match"]))

                st.write("Interest Score")
                st.progress(int(r["interest"]))

                st.write("Final Score")
                st.progress(int(r["final"]))

            st.markdown("### 🧠 Explanation")
            st.info(r["explanation"])

            st.markdown("### 🤖 Engagement")
            st.json(r["response"])

            # 🎯 UNIQUE FEATURE
            feedback = generate_feedback(jd_skills, r["row"])

            st.markdown("### 🎯 Selection Insight")

            if feedback["status"] == "Strong Fit":
                st.success(feedback["message"])
            elif feedback["status"] == "Moderate Fit":
                st.warning(feedback["message"])
            else:
                st.error(feedback["message"])

            st.markdown("---")