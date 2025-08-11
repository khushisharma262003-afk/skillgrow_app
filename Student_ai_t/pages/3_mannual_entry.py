import streamlit as st
import pandas as pd
import requests


# === CONFIG ===
openrouter_api_key = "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"
backend_path = r"C:\Users\HP\OneDrive\Desktop\Student_ai_t\Copy of data(1).xlsx"
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to bottom right, #004d4d, #c1a36f);
        font-family: 'Inter', sans-serif;
        color: white !important;
    }
    label, .stRadio > div, .stCaption, h1, h2, h3, h4, h5, h6, p {
        color: white !important;
    }
    input, textarea {
        background-color: rgba(255,255,255,0.07) !important;
        color: Black !important;
    }
    input::placeholder, textarea::placeholder {
        color: rgba(255,255,255,0.5) !important;
    }
    button[kind="primary"] {
        background: linear-gradient(to right, #c1a36f, #b3935e);
        color: white !important;
        font-weight: 600;
        border-radius: 10px;
        border: none;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)


# === Load Backend Skill Library ===
df_skills = pd.read_excel(backend_path)
df_skills['skill library'] = df_skills['skill library'].apply(lambda x: [s.strip().lower() for s in str(x).split(",")])
available_roles = df_skills['Career Aspiration'].dropna().unique().tolist()

# === Streamlit Setup ===
st.set_page_config(page_title="SkillGrow | Manual Entry + AI", layout="centered")
st.title("🧠 SkillGrow Manual Analyzer")

# === Personal & Education Info ===
st.header("👤 Personal Information")
name = st.text_input("Full Name")

st.header("🎓 Education")
highest_edu = st.selectbox("Highest Completed Education", ["High School", "Diploma", "Bachelor's", "Master's", "PhD"])
current_edu = st.text_input("Currently Pursuing (if any)")
student_year = st.selectbox("Year of Study", ["1st Year", "2nd Year", "3rd Year", "Final Year", "Graduate"])
stream = st.selectbox("Academic Stream", ["Computer Science", "Data Science", "Electronics", "Business", "Arts", "Other"])

# === Experience ===
st.header("💼 Work Experience")
exp_level = st.radio("Experience Level", ["Fresher", "0–2 years", "2–5 years", "5+ years"])
current_role = st.text_input("Current Role (if any)")
projects_built = st.radio("Projects/Internships", ["Yes", "No", "In Progress"])

# === Skills & Aspirations ===
st.header("🧠 Skills & Aspirations")
tech_skills = st.multiselect("Technical Skills", [
    "Python", "SQL", "Power BI", "Excel", "Java", "HTML/CSS/JS", "Streamlit",
    "Git/GitHub", "Figma", "Tableau", "C++"
])
soft_skills = st.multiselect("Soft Skills", [
    "Communication", "Teamwork", "Leadership", "Problem Solving", "Adaptability",
    "Critical Thinking", "Time Management"
])
other_skills = st.text_area("Other Skills")

passion_area = st.multiselect("Passion Areas", [
    "AI/ML", "Web Development", "Data Analysis", "Cybersecurity", "UI/UX", 
    "Project Management", "Digital Marketing", "Teaching", "Entrepreneurship"
])
career_goal = st.selectbox("🎯 Career Aspiration", available_roles)
learning_mode = st.radio("Preferred Learning Mode", [
    "Video tutorials", "Interactive courses", "Text-based blogs", "Mentorship", "Hands-on projects"
])

# === Submit Form ===
if st.button("✅ Submit Info & Analyze"):
    st.success("Profile submitted!")

    resume_skills = [s.strip().lower() for s in tech_skills + soft_skills]
    if other_skills:
        resume_skills += [s.strip().lower() for s in other_skills.split(",") if s.strip()]
    
    # === Backend Skill Match ===
    matched_row = df_skills[df_skills['Career Aspiration'].str.lower() == career_goal.lower()]
    if matched_row.empty:
        st.warning("⚠️ No backend skill mapping available for this role.")
        st.stop()

    required_skills = matched_row.iloc[0]['skill library']
    matched = list(set(resume_skills) & set(required_skills))
    missing = list(set(required_skills) - set(resume_skills))

    st.subheader("📊 Skill Match Summary")
    st.write(f"✅ **Matched Skills:** {matched}")
    st.write(f"⚠️ **Missing Skills:** {missing}")

    # === GPT Recommendation ===
    advisory_prompt = f"""
You're an expert AI career advisor.

Candidate Name: {name}
Aspiration: {career_goal}
Current Skills: {resume_skills}
Missing Skills: {missing}
Learning Mode: {learning_mode}

Tasks:
1. Confirm if candidate is eligible for their goal role.
2. Recommend up to 3 roles they can explore now.
3. Suggest courses for missing skills (Coursera/Udemy) with links.
4. Format your response clearly using markdown and bullet points.
5. Keep tone friendly, motivating, and focused.

Begin with a short greeting that includes their name.
"""

    headers = {"Authorization": f"Bearer {openrouter_api_key}", "Content-Type": "application/json"}
    payload = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [{"role": "user", "content": advisory_prompt}]
    }

    try:
        res = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=payload)
        res.raise_for_status()
        report = res.json()["choices"][0]["message"]["content"]
        st.markdown("### 📘 Career Advisory Report")
        st.markdown(report)
    except Exception as e:
        st.error("❌ AI Recommendation Failed")
        st.code(str(e), language="bash")