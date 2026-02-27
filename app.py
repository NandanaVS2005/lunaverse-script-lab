import streamlit as st

st.set_page_config(page_title="Lunaverse Script Lab", page_icon="🌙", layout="centered")

# Custom CSS Styling
st.markdown("""
    <style>
    body {
        background-color: #0f172a;
    }
    .main {
        background: linear-gradient(to right, #1e293b, #0f172a);
        color: white;
        padding: 20px;
        border-radius: 15px;
    }
    .stButton>button {
        background-color: #6366f1;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
    }
    .stTextArea textarea {
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌙 Lunaverse Script Lab")
st.subheader("✨ Turn Your Story Idea into a Movie Script")

# User Input
idea = st.text_area("🎬 Enter your story idea:")

genre = st.selectbox(
    "🎭 Select Genre:",
    ["Romance 💕", "Action 🔥", "Sci-Fi 🚀", "Fantasy 🧙", "Drama 🎭"]
)

def generate_script(idea, genre):
    return f"""
==============================
        🎬 MOVIE SCRIPT
==============================

Genre: {genre}

--------------------------------
SCENE 1 – INTRODUCTION
--------------------------------
A mysterious beginning unfolds...

Hero: Something feels different today.

Friend: This could change everything.

--------------------------------
SCENE 2 – MAIN STORY
--------------------------------
The story revolves around:

"{idea}"

Hero: I must face this challenge.
Villain: You cannot escape your destiny.

--------------------------------
FINAL SCENE – ENDING
--------------------------------
After struggles and sacrifice...

Hero: This journey changed me forever.

✨ FADE OUT ✨
==============================
"""

if st.button("🚀 Generate Script"):
    if idea.strip() == "":
        st.warning("⚠ Please enter a story idea first!")
    else:
        script = generate_script(idea, genre)
        st.success("🎉 Script Generated Successfully!")
        st.text_area("📜 Your Script:", script, height=400)