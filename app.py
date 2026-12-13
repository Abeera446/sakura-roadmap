import random

import streamlit as st
from groq import Groq

MODEL = "openai/gpt-oss-120b"

st.set_page_config(page_title="Sakura Roadmap", page_icon="🌸", layout="centered")

# ---------- Cherry blossom theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@700&family=Nunito:wght@400;700&display=swap');

.stApp {
    background: linear-gradient(180deg, #ffe3ee 0%, #fff5f8 55%, #ffeaf2 100%);
    color: #4a2335;
    font-family: 'Nunito', sans-serif;
}
header[data-testid="stHeader"] { background: transparent; }
h1, h2, h3 { font-family: 'Shippori Mincho', serif !important; color: #a8325e !important; }
h1 { text-align: center; }
.subtitle { text-align: center; margin-bottom: 1.5rem; }

div[data-testid="stForm"] {
    background: rgba(255, 255, 255, 0.85);
    border: 2px solid #f6b8cf;
    border-radius: 24px;
    padding: 1.5rem;
}
div[data-testid="stFormSubmitButton"] button, div[data-testid="stDownloadButton"] button {
    background: #c2446e;
    color: white;
    border: none;
    border-radius: 999px;
}
div[data-testid="stFormSubmitButton"] button:hover, div[data-testid="stDownloadButton"] button:hover {
    background: #a8325e;
    color: white;
}

.petal {
    position: fixed; top: -5vh; z-index: 0; pointer-events: none;
    width: 14px; height: 18px; background: #ffb3cc; opacity: 0.7;
    border-radius: 100% 0 100% 40%;
    animation: fall linear infinite;
}
@keyframes fall {
    to { transform: translate(80px, 110vh) rotate(360deg); }
}
@media (prefers-reduced-motion: reduce) { .petal { display: none; } }
</style>
""", unsafe_allow_html=True)

# Falling petals (fixed seed so they don't jump around on every rerun)
rng = random.Random(7)
petals = "".join(
    f'<span class="petal" style="left:{rng.randint(0, 98)}%;'
    f'animation-duration:{rng.randint(9, 18)}s;animation-delay:-{rng.randint(0, 15)}s"></span>'
    for _ in range(18)
)
st.markdown(petals, unsafe_allow_html=True)

# ---------- Header ----------
st.title("🌸 Sakura Roadmap 🌸")
st.markdown('<p class="subtitle">Plant a skill today and watch it bloom, week by week.</p>',
            unsafe_allow_html=True)

# ---------- Inputs ----------
with st.form("roadmap_form"):
    skill = st.text_input("What skill do you want to learn?",
                          placeholder="e.g. Python, graphic design, public speaking",
                          max_chars=100)
    level = st.selectbox("Your current level",
                         ["Beginner", "Intermediate", "I have good knowledge"])
    duration = st.selectbox("When do you want to finish?",
                            ["2 weeks", "1 month", "2 months", "3 months", "6 months"],
                            index=1)
    hours = st.selectbox("How many hours can you study per week?",
                         ["1-3 hours", "4-7 hours", "8-14 hours", "15-20 hours", "20+ hours"],
                         index=1)
    submitted = st.form_submit_button("Grow my roadmap 🌷", use_container_width=True)


# Use the key from Secrets if there is one; otherwise ask for it (handy when run locally)
try:
    api_key = st.secrets["GROQ_API_KEY"]
except Exception:
    api_key = st.text_input("Paste your Groq API key", type="password").strip()


def generate_roadmap(skill, level, duration, hours):
    client = Groq(api_key=api_key)
    prompt = f"""Create a learning roadmap.
Skill: {skill}
Current level: {level}
Total duration: {duration}
Study time: {hours} per week

Use Markdown with these sections:
1. Goal: what the learner will be able to do by the end (be realistic for the time available).
2. Topics to cover, in order.
3. Weekly plan: for each week give the focus, what to do, and a small practice task.
   If the duration is longer than 8 weeks, group the weeks in pairs.
4. Final project.
5. Free resources.
6. A few tips.
Use headings and bullet lists, not tables. Keep it concise.
In the resources section, give names only. Never write URLs or mention that links are left out."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a friendly, practical learning coach."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.6,
        max_completion_tokens=5000,
        reasoning_effort="low",
    )
    return response.choices[0].message.content


# ---------- Output ----------
if submitted:
    if not skill.strip():
        st.warning("Please type the skill you want to learn 🌸")
    elif not api_key:
        st.warning("Please paste your Groq API key first 🔑")
    else:
        try:
            with st.spinner("Your roadmap is blooming..."):
                st.session_state.roadmap = generate_roadmap(skill.strip(), level, duration, hours)
        except Exception as error:
            st.session_state.pop("roadmap", None)
            st.error(f"Couldn't create the roadmap. Check your Groq API key and try again.\n\nDetails: {error}")

if st.session_state.get("roadmap"):
    st.markdown(st.session_state.roadmap)
    st.download_button("Download my roadmap", st.session_state.roadmap,
                       file_name="my_roadmap.md", use_container_width=True)
