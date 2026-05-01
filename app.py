import streamlit as st
import streamlit.components.v1 as components
import time
import random

st.set_page_config(page_title="Say The Word!", layout="centered")

# CSS for the "Carbon Copy" look
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bungee&display=swap');
    .main { background-color: #FDF9F3; }
    .title { font-family: 'Bungee', cursive; color: #E67E22; text-align: center; font-size: 45px; margin-bottom:0; }
    .subtitle { text-align: center; color: #34495E; font-weight: bold; margin-top:-10px; }
    .card-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-top: 20px; }
    .card { 
        border: 2px solid #2C3E50; border-radius: 8px; padding: 15px; 
        text-align: center; background: white; transition: background 0.2s;
    }
    .active-card { background-color: #2ECC71 !important; color: white !important; transform: scale(1.05); }
    .leaderboard { border: 2px solid #2C3E50; border-radius: 8px; padding: 10px; background: white; }
    </style>
    """, unsafe_allow_html=True)

# Header
st.markdown("<h1 class='title'>SAY THE WORD!</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>🎤 ON THE BEAT CHALLENGE 🎤</p>", unsafe_allow_html=True)

# Layout
col_main, col_side = st.columns([3, 1])

with col_side:
    st.markdown("<div class='leaderboard'><strong>🏆 LEADERBOARD</strong><br><small>No scores yet!</small></div>", unsafe_allow_html=True)

with col_main:
    name = st.text_input("Your Name:", placeholder="Enter name...")
    level = st.select_slider("", options=["LVL 1", "LVL 2", "LVL 3", "LVL 4"])
    
    st.markdown("### ROUND 1 / 5 ⭐ 0")
    
    # The Game Logic (Rhyming words like the image)
    words = [{"icon": "🎩", "text": "Hat"}, {"icon": "🐱", "text": "Cat"}]
    game_words = [random.choice(words) for _ in range(8)]
    
    # Display the grid
    cols = st.columns(4)
    cols2 = st.columns(4)
    
    for i in range(4):
        cols[i].markdown(f"<div id='card-{i}' class='card'><h3>{game_words[i]['icon']}</h3>{game_words[i]['text']}</div>", unsafe_allow_html=True)
        cols2[i].markdown(f"<div id='card-{i+4}' class='card'><h3>{game_words[i+4]['icon']}</h3>{game_words[i+4]['text']}</div>", unsafe_allow_html=True)

    # JavaScript Bridge for Voice Recognition and Rhythmic Highlighting
    if st.button("▶ START"):
        components.html(f"""
            <script>
            const words = { [w['text'].toLowerCase() for w in game_words] };
            let currentIdx = 0;
            
            // 1. Start Voice Recognition
            const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
            recognition.continuous = true;
            recognition.lang = 'en-US';
            
            recognition.onresult = (event) => {{
                const transcript = event.results[event.results.length - 1][0].transcript.trim().toLowerCase();
                console.log("Heard:", transcript);
            }};

            // 2. Rhythmic Flashing Logic
            function flashCard(i) {{
                if (i > 0) document.querySelectorAll('.card')[i-1].style.backgroundColor = "white";
                if (i < 8) {{
                    document.querySelectorAll('.card')[i].style.backgroundColor = "#2ECC71";
                    setTimeout(() => flashCard(i + 1), 1000); // 1 second "beat"
                }}
            }}
            
            recognition.start();
            flashCard(0);
            </script>
        """, height=0)

    st.markdown("""
    <div style='background: white; border: 1px solid #CCC; padding: 10px; margin-top: 20px; border-radius: 5px;'>
    <b style='color: red;'>HOW TO PLAY</b><br>
    1. Enter name, pick level, click START.<br>
    2. 2s countdown — memorise the words.<br>
    3. <b>GO!</b> Cards flash green. Say the word as it lights up!
    </div>
    """, unsafe_allow_html=True)