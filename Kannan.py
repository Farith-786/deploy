import streamlit as st
import streamlit.components.v1 as components
import base64
import time
from datetime import date
from PIL import Image
from io import BytesIO

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Happy Birthday Kannan",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# CUSTOM CSS DESIGN
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Poppins:wght@300;400;600;800&display=swap');

.stApp {
    background: linear-gradient(
        135deg,
        #090019,
        #240046,
        #3c096c,
        #10002b
    );
    color: white;
    font-family: 'Poppins', sans-serif;
}

header, footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

.hero {
    text-align: center;
    padding: 45px 15px;
    border-radius: 30px;
    background: linear-gradient(
        120deg,
        rgba(255,215,0,0.15),
        rgba(255,0,128,0.15),
        rgba(100,0,255,0.2)
    );
    border: 2px solid rgba(255,215,0,0.5);
    box-shadow: 0 0 35px rgba(255,215,0,0.2);
}

.hero h1 {
    font-family: 'Pacifico', cursive;
    font-size: clamp(38px, 8vw, 75px);
    color: #FFD700;
    text-shadow: 0 0 20px #ff8c00;
    animation: glow 2s infinite alternate;
}

.hero h2 {
    color: white;
    font-size: clamp(20px, 4vw, 35px);
}

@keyframes glow {
    from { text-shadow: 0 0 10px gold; }
    to { text-shadow: 0 0 35px orange, 0 0 50px gold; }
}

.card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,215,0,0.4);
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    margin: 15px 0;
    box-shadow: 0 5px 25px rgba(0,0,0,0.2);
}

.card h2 {
    color: #FFD700;
}

.gold-text {
    color: #FFD700;
    font-weight: bold;
}

.message {
    font-size: 19px;
    line-height: 2;
    text-align: center;
    padding: 30px;
    border-radius: 20px;
    background: linear-gradient(
        135deg,
        rgba(255,215,0,0.12),
        rgba(255,0,128,0.12)
    );
    border: 1px solid gold;
}

.photo-frame {
    border: 5px solid #FFD700;
    border-radius: 25px;
    padding: 8px;
    box-shadow: 0 0 30px gold;
    max-width: 450px;
    margin: auto;
}

.footer {
    text-align: center;
    padding: 25px;
    color: #FFD700;
    font-size: 15px;
}

div.stButton > button {
    background: linear-gradient(45deg, #FFD700, #FF8C00);
    color: #21002f;
    border: none;
    border-radius: 30px;
    font-weight: 800;
    padding: 12px 25px;
    transition: 0.3s;
    width: 100%;
}

div.stButton > button:hover {
    transform: scale(1.04);
    box-shadow: 0 0 25px gold;
    color: black;
}

section[data-testid="stSidebar"] {
    background: #17002c;
}

div[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.07);
    padding: 15px;
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# FLOATING CELEBRATION ANIMATION
# ==========================================

components.html("""
<div style="position:fixed;top:0;left:0;width:100%;
height:100%;pointer-events:none;z-index:9999;overflow:hidden;">

<style>
.confetti {
    position:absolute;
    top:-20px;
    width:10px;
    height:15px;
    animation: fall linear infinite;
}

@keyframes fall {
    0% {transform:translateY(-10vh) rotate(0deg);opacity:1;}
    100% {transform:translateY(110vh) rotate(720deg);opacity:0;}
}
</style>

<script>
const colors = ['#FFD700','#FF1493','#00FFFF',
                '#7FFF00','#FF4500','#FFFFFF'];

for(let i=0;i<65;i++){
    let el=document.createElement('div');
    el.className='confetti';
    el.style.left=Math.random()*100+'%';
    el.style.background=colors[
        Math.floor(Math.random()*colors.length)
    ];
    el.style.animationDuration=(4+Math.random()*7)+'s';
    el.style.animationDelay=(Math.random()*8)+'s';
    document.body.appendChild(el);
}
</script>
</div>
""", height=0)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🎉 Birthday Control Room")

    st.write("Welcome to Kannan's birthday celebration!")

    st.markdown("---")

    st.subheader("📸 Upload Birthday Photo")

    uploaded_photo = st.file_uploader(
        "Choose Kannan's photograph",
        type=["jpg", "jpeg", "png"]
    )

    st.markdown("---")

    st.subheader("🎵 Birthday Music")

    uploaded_music = st.file_uploader(
        "Upload birthday music",
        type=["mp3", "wav", "ogg"]
    )

    st.markdown("---")

    st.subheader("💌 Personal Wishes")

    sender = st.text_input(
        "Your Name",
        value="Your Loving Friend"
    )

    st.markdown("---")

    st.caption("Made with ❤️ using Python & Streamlit")


# ==========================================
# HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">

    <h1>🎂 HAPPY BIRTHDAY 🎂</h1>

    <h2>✨ KANNAN ✨</h2>

    <h3 style="color:#ffffff;">
        Today Is Your Special Day!
    </h3>

    <p style="font-size:22px;color:#FFD700;">
        🎊 25 NOVEMBER 2026 🎊
    </p>

    <p style="font-size:18px;">
        A Celebration Of Happiness, Friendship & Memories
    </p>

</div>
""", unsafe_allow_html=True)


st.write("")


# ==========================================
# PHOTO SECTION
# ==========================================

st.markdown(
    "<h2 style='text-align:center;color:#FFD700;'>"
    "📸 BIRTHDAY STAR OF THE DAY 📸</h2>",
    unsafe_allow_html=True
)

if uploaded_photo:

    image = Image.open(uploaded_photo)

    st.markdown('<div class="photo-frame">', unsafe_allow_html=True)

    st.image(
        image,
        caption="Our Birthday Superstar - Kannan ❤️",
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

else:

    st.info(
        "Upload Kannan's photo from the sidebar "
        "to display him on the birthday website."
    )


st.write("")


# ==========================================
# BIRTHDAY COUNTDOWN / AGE-NEUTRAL STATS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h1>🎂</h1>
        <h2>One Special Day</h2>
        <p>Made for Kannan</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h1>❤️</h1>
        <h2>Endless Happiness</h2>
        <p>Wishes from the heart</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h1>🌟</h1>
        <h2>Bright Future</h2>
        <p>Success and blessings</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# BIRTHDAY MESSAGE
# ==========================================

st.markdown("""
<div class="card">

<h1 style="font-size:45px;">💖</h1>

<h2>Dear Kannan!</h2>

<div class="message">

On this beautiful and wonderful day, I wish you
a very HAPPY BIRTHDAY!

May your life always be filled with happiness,
success, good health, peace and unlimited joy.

May every dream you have come true.
May every challenge make you stronger.
May every new day bring you new opportunities.

Keep smiling, keep shining, and never stop
believing in yourself.

You deserve all the beautiful things
that life has to offer.

<strong style="color:#FFD700;">
WISHING YOU AN AMAZING YEAR AHEAD!
</strong>

</div>

</div>
""", unsafe_allow_html=True)


# ==========================================
# MUSIC SECTION
# ==========================================

st.markdown("""
<h2 style="text-align:center;color:#FFD700;">
🎵 LET THE CELEBRATION BEGIN 🎵
</h2>
""", unsafe_allow_html=True)

if uploaded_music:

    st.audio(uploaded_music, format="audio/mp3")

else:

    st.info(
        "Upload your favourite birthday song in the sidebar "
        "to play it here."
    )


# ==========================================
# SPECIAL SURPRISE
# ==========================================

st.markdown("---")

st.markdown("""
<h1 style="text-align:center;color:#FFD700;">
🎁 A SPECIAL SURPRISE FOR KANNAN 🎁
</h1>

<p style="text-align:center;font-size:18px;">
Click below to unlock your special birthday wishes!
</p>
""", unsafe_allow_html=True)

if st.button("🎁 OPEN YOUR BIRTHDAY SURPRISE"):

    st.balloons()
    st.snow()

    st.markdown("""
    <div class="hero">

        <h1>🎉 SURPRISE KANNAN! 🎉</h1>

        <h2>YOU ARE ONE OF A KIND!</h2>

        <p style="font-size:22px;">
            May your smile never fade.
        </p>

        <p style="font-size:22px;">
            May your success have no limits.
        </p>

        <p style="font-size:22px;">
            May your happiness last forever.
        </p>

        <h1>❤️ LOTS OF LOVE ❤️</h1>

    </div>
    """, unsafe_allow_html=True)


# ==========================================
# BIRTHDAY WISHES GENERATOR
# ==========================================

st.markdown("---")

st.markdown("""
<h2 style="text-align:center;color:#FFD700;">
🌟 A MESSAGE FROM YOUR FRIEND 🌟
</h2>
""", unsafe_allow_html=True)

wish = st.selectbox(
    "Choose a birthday wish",
    [
        "Friendship",
        "Success",
        "Happiness",
        "Motivation",
        "Dreams"
    ]
)

wishes = {
    "Friendship":
        "A true friend is one of life's greatest gifts. "
        "May our friendship continue to grow forever!",

    "Success":
        "May you reach every milestone and achieve "
        "everything you work hard for!",

    "Happiness":
        "May every sunrise bring happiness and "
        "every sunset bring peaceful memories!",

    "Motivation":
        "Never give up on your dreams. "
        "Your hard work today will create your success tomorrow!",

    "Dreams":
        "Dream big, work hard, stay humble, "
        "and make your dreams a beautiful reality!"
}

st.markdown(
    f"""
    <div class="message">
        <h2 style="color:#FFD700;">Dear Kannan ❤️</h2>
        {wishes[wish]}
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# SHAREABLE BIRTHDAY MESSAGE
# ==========================================

st.markdown("---")

st.markdown("""
<h2 style="text-align:center;color:#FFD700;">
💌 BIRTHDAY GREETING
</h2>
""", unsafe_allow_html=True)

birthday_text = f"""
🎂 HAPPY BIRTHDAY KANNAN! 🎂

Wishing you a fantastic birthday!

May your life be filled with happiness,
good health, success, love and peace.

Keep smiling and keep shining!

With love,
{sender} ❤️
"""

st.text_area(
    "Your Birthday Greeting",
    value=birthday_text,
    height=180
)


# ==========================================
# FINAL CELEBRATION
# ==========================================

st.markdown("---")

if st.button("🎊 FINAL GRAND CELEBRATION 🎊"):

    st.balloons()

    st.snow()

    st.toast(
        "Happy Birthday Kannan! Have an amazing year!",
        icon="🎂"
    )

    st.success(
        "🎉 Three Cheers for Kannan! "
        "Hip Hip Hooray! Hip Hip Hooray! Hip Hip Hooray! 🎉"
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">

<h2>🎂 HAPPY BIRTHDAY KANNAN 🎂</h2>

<p>
May this birthday be the beginning of
your most wonderful year!
</p>

<p style="font-size:20px;">
❤️ Designed with Love & Python ❤️
</p>

<p>
Birthday Celebration Project | 2026
</p>

</div>
""", unsafe_allow_html=True)

st.caption("© 2026 | Special Birthday Celebration")
