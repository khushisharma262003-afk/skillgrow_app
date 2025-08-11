import streamlit as st

import requests

import json



# ✅ Set your API key

openrouter_api_key = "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"  # Replace this with your real OpenRouter key

st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to bottom right, #004d4d, #c1a36f);
        font-family: 'Inter', sans-serif;
        color: light green !important;
    }
    label, .stRadio > div, .stCaption, h1, h2, h3, h4, h5, h6, p {
        color: white !important;
    }
    input, textarea {
        background-color: rgba(255,255,255,0.07) !important;
        color: Blacks !important;
    }
    input::placeholder, textarea::placeholder {
        color: rgba(255,255,255,0.5) !important;
    }
    button[kind="primary"] {
        background: linear-gradient(to right, #c1a36f, #b3935e);
        color: light green!important;
        font-weight: 600;
        border-radius: 10px;
        border: none;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# 🎯 Quiz Logic

def run_quiz():

    with st.form("quiz_form"):

        st.write("✨ Quick Career Preference Survey")

        q1 = st.radio("Do you prefer working with data or people?", ["Data", "People"])

        q2 = st.slider("Enjoy solving technical problems?", 1, 5)

        q3 = st.radio("Are you more analytical or creative?", ["Analytical", "Creative"])

        submitted = st.form_submit_button("Submit")

    if submitted:

        career_type = "Tech/Data" if q1 == "Data" and q2 >= 4 else "People-Focused"

        trait = q3

        return {"career_focus": career_type, "personality_trait": trait}

    return None



# 🎨 Streamlit Layout

st.title("Career Personality Quiz 🎯")



# Section 1: Career Aspiration & Motivation

st.header("Your Motivation & Career Goals")

goal = st.text_input("✨ What's your ideal career 5 years from now?")

success_def = st.radio(

    "🌟 How do you define success in your career?",

    ["Making an impact", "Achieving financial security", "Becoming a subject matter expert", "Leading teams", "Building something new"]

)

values = st.multiselect(

    "💬 Which of these values are most important to you?",

    ["Innovation", "Stability", "Flexibility", "Recognition", "Growth", "Autonomy"]

)



# Section 2: Work Style & Preference

st.header("Your Work Preferences")

work_mode = st.radio("🤝 Do you prefer working:", ["Independently", "In collaborative teams", "Flexible depending on the task"])

challenge_pref = st.selectbox(

    "⚙ What kind of tasks excite you most?",

    ["Solving complex problems", "Designing creative solutions", "Building systems/tools", "Communicating insights", "Organizing projects"]

)

environment = st.radio("🏢 What work environment suits you best?", ["Startup", "Corporate", "Academia", "Freelance", "Government"])



# Section 3: Current Skill Readiness

st.header("Your Current Tech Confidence")

python_conf = st.slider("🐍 How confident are you with Python?", 0, 5, 2)

sql_conf = st.slider("🗃 SQL confidence level", 0, 5, 3)

project_exp = st.radio("🧪 Have you built any personal or group projects?", ["Yes", "No", "In Progress"])



# Section 4: Personality Tendencies

st.header("Behavioral Tendencies")

openness = st.radio("🧠 How do you react to new tools or workflows?", ["Excited to try", "Cautious but curious", "Prefer stability"])

resilience = st.selectbox(

    "🛠 What do you do when something goes wrong in a project?",

    ["Reflect and retry", "Ask for help", "Drop and switch tasks", "Stick to original plan no matter what"]

)

planning_style = st.radio("📅 Planning style:", ["Detailed planner", "Flexible improviser", "Deadline-driven", "Task-list centric"])



# 🧠 AI Feedback Generator using OpenRouter

def generate_feedback_openrouter(prompt):

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {

        "Authorization": f"Bearer {openrouter_api_key}",

        "Content-Type": "application/json"

    }

    payload = {

        "model": "openai/gpt-3.5-turbo",

        "messages": [{"role": "user", "content": prompt}],

        "temperature": 0.7,

        "max_tokens": 400

    }



    response = requests.post(url, headers=headers, data=json.dumps(payload))

    result = response.json()

    return result["choices"][0]["message"]["content"]



# 🎉 Final Submission Button

if st.button("Submit Quiz"):

    if goal and values:

        prompt = f"""

You are an encouraging career advisor. Based on the user's responses to a career quiz, generate an insightful, motivational analysis including:



1. Their passion and motivation levels related to their career aspiration.

2. Traits like creativity or analytical strength based on task preferences and values.

3. How confident and prepared they are technically, especially Python and SQL.

4. Their response to challenges and how resilient they appear.

5. Any area where they may lack confidence or experience — but frame it positively, offering encouraging growth suggestions.



Responses:

- Career aspiration: {goal}

- Definition of success: {success_def}

- Core values: {', '.join(values)}

- Python confidence: {python_conf}/5

- SQL confidence: {sql_conf}/5

- Project experience: {project_exp}

- Openness to new tools: {openness}

- Resilience behavior: {resilience}

- Task preference: {challenge_pref}

- Planning style: {planning_style}



Keep the tone supportive, growth-oriented, and concise (under 300 words). Use emojis sparingly but warmly.

"""

        feedback = generate_feedback_openrouter(prompt)

        st.success("✅ Response recorded!")

        st.markdown("### 🧭 Personalized Feedback")

        st.write(feedback)

    else:

        st.warning("⚠ Please fill out all sections before submitting.")