
import streamlit as st

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Prachi Singh | Professional Portfolio",
    page_icon="✨",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #F8F6F2;
    color: #292929;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

h1, h2, h3 {
    color: #292929;
}

.hero {
    background-color: #EAE3D8;
    padding: 45px;
    border-radius: 18px;
    text-align: center;
}

.hero p {
    font-size: 18px;
    color: #55504A;
}

.project {
    background-color: #FFFFFF;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E8E2D9;
    margin-bottom: 15px;
}

.small {
    color: #77716A;
    font-size: 14px;
}

a {
    color: #80664D !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("PRAChi SINGH")
st.sidebar.caption("MY PROFESSIONAL PORTFOLIO")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "About Me",
        "Skills",
        "Experience",
        "Projects",
        "AI & Future of Work",
        "Contact"
    ]
)

# ---------------- HOME ----------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Hi, I'm Prachi Singh ✨</h1>
        <p>Business | Digital Marketing | Creativity | AI</p>
        <p>
        Exploring ideas, understanding people and creating
        meaningful experiences through business and technology.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.header("Welcome to My Portfolio")

    st.write("""
    I am a management student interested in digital marketing,
    brand development, consumer behaviour and emerging technologies.

    I enjoy combining creativity with strategic thinking to
    understand business challenges and explore new opportunities.

    This portfolio showcases my academic journey, professional
    experiences, projects and learning in the evolving world of AI.
    """)

    st.info("Curious mind. Creative thinker. Continuous learner.")

# ---------------- ABOUT ME ----------------

elif page == "About Me":

    st.title("About Me")

    st.write("""
    I am a management student with a keen interest in marketing,
    brand management and business strategy.

    Through my academic projects and internship experiences,
    I have developed an understanding of social media marketing,
    SEO, content creation and consumer engagement.

    I enjoy learning new tools, exploring creative ideas and
    understanding how technology can improve business processes.

    My goal is to grow into a professional who combines
    strategic thinking, creativity and technology to create
    meaningful business impact.
    """)

    st.subheader("My Interests")

    st.write("""
    - Brand Management
    - Digital Marketing
    - Consumer Behaviour
    - Artificial Intelligence
    - Creative Content Development
    - Business Strategy
    """)

# ---------------- SKILLS ----------------

elif page == "Skills":

    st.title("My Skills")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Marketing Skills")
        st.write("""
        - Social Media Marketing
        - Search Engine Optimization
        - Content Strategy
        - Brand Positioning
        - Market Research
        - Consumer Insights
        """)

    with col2:
        st.subheader("Professional Skills")
        st.write("""
        - Communication
        - Team Collaboration
        - Creative Thinking
        - Problem Solving
        - Adaptability
        - Presentation Skills
        """)

    st.subheader("Technical & Digital Skills")

    st.write("""
    - Microsoft Excel
    - Canva
    - Google Analytics
    - Google Ads
    - Python (Learning)
    - SQL (Learning)
    - GitHub (Learning)
    - Streamlit (Learning)
    """)

# ---------------- EXPERIENCE ----------------

elif page == "Experience":

    st.title("Professional Experience")

    st.markdown("""
    <div class="project">
        <h3>Digital Marketing Intern</h3>
        <b>Acharya Ganesh</b>
        <p class="small">July 2024 – November 2024</p>
        <p>
        Worked on SEO-related activities and gained practical
        exposure to digital marketing, keyword research,
        website optimisation and online visibility.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="project">
        <h3>Social Media Intern</h3>
        <b>Caterspoint</b>
        <p class="small">March 2026 – June 2026</p>
        <p>
        Worked on social media content, creative development
        and brand communication. Also handled social media
        responsibilities for Saladspoint, a second brand
        of Caterspoint.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- PROJECTS ----------------

elif page == "Projects":

    st.title("My Projects")

    st.markdown("""
    <div class="project">
        <h3>1. Affiliate Marketing Website</h3>
        <p>
        Explored affiliate marketing by creating a website
        and generating sales through online promotion.
        </p>
        <b>Focus:</b> Digital Marketing | Online Business
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="project">
        <h3>2. Social Media Marketing – Caterspoint</h3>
        <p>
        Worked on content ideas, social media creatives
        and brand communication for Caterspoint.
        </p>
        <b>Focus:</b> Content Creation | Social Media
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="project">
        <h3>3. Saladspoint Brand Communication</h3>
        <p>
        Developed social media content concepts and
        promotional ideas for Saladspoint.
        </p>
        <b>Focus:</b> Brand Communication | Creative Strategy
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="project">
        <h3>4. Academic & Capstone Projects</h3>
        <p>
        A collection of academic assignments, business
        case studies and collaborative projects.
        </p>
        <b>Focus:</b> Business Analysis | Research | Strategy
    </div>
    """, unsafe_allow_html=True)

# ---------------- AI & FUTURE OF WORK ----------------

elif page == "AI & Future of Work":

    st.title("AI & Future of Work")

    st.write("""
    My learning journey in AI focuses on understanding how
    emerging technologies are transforming businesses,
    workplace processes and decision-making.
    """)

    st.subheader("My Learning Areas")

    st.write("""
    - Artificial Intelligence and Business
    - Generative AI Tools
    - Agentic Workflows
    - Python and Business Analytics
    - GitHub and Version Control
    - Streamlit Applications
    - Data Management
    - Human-AI Collaboration
    """)

    st.subheader("Practical Projects")

    st.info("""
    This section will showcase my AI assignments,
    GitHub repositories, Streamlit applications,
    workflow automation and course projects.
    """)

    st.caption("More project evidence will be added as I progress through the course.")

# ---------------- CONTACT ----------------

elif page == "Contact":

    st.title("Let's Connect!")

    st.write("""
    Thank you for visiting my portfolio.

    I am always open to learning opportunities,
    meaningful collaborations and professional connections.
    """)

    st.write("📧 Email: YOUR_EMAIL_HERE")

    st.write("🔗 LinkedIn: YOUR_LINKEDIN_PROFILE_HERE")

    st.write("💻 GitHub: YOUR_GITHUB_PROFILE_HERE")

    st.markdown("---")
    st.caption("© 2026 Prachi Singh | Personal Professional Portfolio")
