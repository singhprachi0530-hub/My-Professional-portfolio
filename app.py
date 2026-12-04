
import streamlit as st
from pathlib import Path

# ==================================================
# PRACHI SINGH - PROFESSIONAL E-PORTFOLIO
# ==================================================

st.set_page_config(
    page_title="Prachi Singh | Professional Portfolio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).parent
PROFILE = ROOT / "profile.webp"
CV_FILE = ROOT / "Prachi_Singh_CV.pdf"

# ==================================================
# CUSTOM WEBSITE DESIGN
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background-color: #FBF9F6;
    color: #35231F;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    color: #35231F;
    font-family: 'Playfair Display', serif !important;
}

[data-testid="stSidebar"] {
    background-color: #F1E8DF;
}

.hero {
    background: linear-gradient(120deg, #F0E4D9, #FBF8F4);
    border: 1px solid #E6D8CD;
    border-radius: 24px;
    padding: 35px;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 52px;
    font-weight: bold;
    color: #35231F;
}

.hero-sub {
    color: #705E56;
    font-size: 17px;
    line-height: 1.8;
}

.section-kicker {
    color: #987260;
    text-transform: uppercase;
    letter-spacing: 2px;
    font-size: 12px;
    font-weight: bold;
}

.project-card {
    background: white;
    border: 1px solid #EADFD6;
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 16px;
}

.project-card h3 {
    margin-top: 5px;
}

.muted {
    color: #766760;
    line-height: 1.7;
}

.tag {
    display: inline-block;
    background: #F2E8DF;
    color: #765342;
    border-radius: 20px;
    padding: 5px 12px;
    margin: 4px;
    font-size: 12px;
}

.quote {
    background: #F7F0E9;
    border-left: 4px solid #B68E78;
    padding: 15px;
    border-radius: 10px;
}

div.stButton > button,
div.stDownloadButton > button {
    border-radius: 30px;
    background: #9B705C;
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    if PROFILE.exists():
        st.image(str(PROFILE), width=180)

    st.markdown("## PRACHI SINGH")

    st.caption("PGDM | BUSINESS | MARKETING | AI")

    st.markdown("---")

    page = st.radio(
        "EXPLORE MY PORTFOLIO",
        [
            "Home",
            "About Me",
            "Education",
            "Skills",
            "Experience",
            "Projects",
            "AI & Future of Work",
            "Certificates",
            "Resume & Contact"
        ]
    )

    st.markdown("---")

    st.caption("Curious mind. Creative soul. Future-ready professional.")


# ==================================================
# REUSABLE FUNCTIONS
# ==================================================

def heading(kicker, title, intro=None):

    st.markdown(
        f'<div class="section-kicker">{kicker}</div>',
        unsafe_allow_html=True
    )

    st.title(title)

    if intro:
        st.markdown(
            f'<p class="muted">{intro}</p>',
            unsafe_allow_html=True
        )


def project_card(title, category, description, role, tools=None):

    tools = tools or []

    st.markdown(f"""
    <div class="project-card">

        <div class="section-kicker">{category}</div>

        <h3>{title}</h3>

        <p class="muted">{description}</p>

        <b>My role / focus:</b>

        <p class="muted">{role}</p>

        <div>
        {''.join([f'<span class="tag">{t}</span>' for t in tools])}
        </div>

    </div>
    """, unsafe_allow_html=True)


# ==================================================
# 1. HOME PAGE
# ==================================================

if page == "Home":

    left, right = st.columns([1.5, 1])

    with left:

        st.markdown("""
        <div class="hero">

            <div class="section-kicker">
            MY PROFESSIONAL E-PORTFOLIO
            </div>

            <div class="hero-title">
            Prachi Singh ✨
            </div>

            <div class="hero-sub">
            <b>PGDM | Business | Digital Marketing | AI</b>
            </div>

            <p class="hero-sub">
            Curious mind. Creative soul. Future-ready professional.
            </p>

            <p class="hero-sub">
            Exploring ideas, understanding people and creating
            meaningful experiences through business and technology.
            </p>

        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        I am a management student interested in digital marketing,
        brand development, consumer behaviour and emerging technologies.

        I enjoy combining creativity with strategic thinking to
        understand business challenges and explore new opportunities.

        This portfolio showcases my academic journey, professional
        experiences, projects and learning in the evolving world of AI.
        """)

        if CV_FILE.exists():

            with open(CV_FILE, "rb") as file:

                st.download_button(
                    "Download My CV",
                    file,
                    file_name="Prachi_Singh_CV.pdf",
                    mime="application/pdf"
                )

    with right:

        if PROFILE.exists():

            st.image(
                str(PROFILE),
                use_container_width=True
            )

        else:

            st.warning("Please upload profile.webp to GitHub.")

    st.markdown("---")

    st.subheader("A Little About My Journey")

    c1, c2, c3 = st.columns(3)

    c1.metric("Academic Foundation", "BBA")
    c2.metric("Current Programme", "PGDM")
    c3.metric("Areas of Interest", "Marketing + AI")

    st.markdown("""
    <div class="quote">
    "This portfolio is not just my work.
    It is my journey of learning, creating and growing."
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# 2. ABOUT ME
# ==================================================

elif page == "About Me":

    heading(
        "PROFILE",
        "Who Am I?",
        "A management student who believes every experience is an opportunity to learn, create and grow."
    )

    st.markdown("""
    I am **Prachi Singh**, currently pursuing a Post Graduate
    Diploma in Management (PGDM).

    I completed my Bachelor of Business Administration (BBA)
    from United College of Education, Greater Noida,
    affiliated with GGSIPU.

    My interests include brand management, digital marketing,
    consumer insights, business strategy and the practical
    application of emerging technologies.

    Through my internships and academic projects, I have
    developed an understanding of how brands communicate,
    how customers make decisions and how data can support
    business recommendations.

    I value curiosity, consistency, communication and
    thoughtful problem-solving.
    """)

    st.subheader("What Motivates Me")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("""
        <div class="project-card">
        <h3>What I Bring</h3>
        <p class="muted">
        Creative thinking<br>
        Analytical thinking<br>
        Communication<br>
        Teamwork<br>
        Adaptability
        </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:

        st.markdown("""
        <div class="project-card">
        <h3>Where I Want to Grow</h3>
        <p class="muted">
        Brand Management<br>
        Marketing Strategy<br>
        Consumer Insights<br>
        Business Analytics<br>
        AI-enabled Business
        </p>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# 3. EDUCATION
# ==================================================

elif page == "Education":

    heading(
        "ACADEMIC JOURNEY",
        "Education",
        "My academic background and management learning."
    )

    st.markdown("""
    <div class="project-card">
    <div class="section-kicker">2026 - PRESENT</div>
    <h3>Post Graduate Diploma in Management (PGDM)</h3>
    <p class="muted">
    Fortune Institute of International Business (FIIB), New Delhi
    </p>
    </div>

    <div class="project-card">
    <div class="section-kicker">2022 - 2025</div>
    <h3>Bachelor of Business Administration (BBA)</h3>
    <p class="muted">
    United College of Education, Greater Noida<br>
    Guru Gobind Singh Indraprastha University (GGSIPU)<br>
    CGPA: 8.88
    </p>
    </div>

    <div class="project-card">
    <div class="section-kicker">2022</div>
    <h3>Class XII - CBSE</h3>
    <p class="muted">
    DAV Public School
    </p>
    </div>

    <div class="project-card">
    <div class="section-kicker">2020</div>
    <h3>Class X - CBSE</h3>
    <p class="muted">
    DAV Public School
    </p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# 4. SKILLS
# ==================================================

elif page == "Skills":

    heading(
        "CAPABILITIES",
        "Skills & Strengths",
        "A combination of marketing, business, digital and interpersonal skills."
    )

    c1, c2 = st.columns(2)

    with c1:

        st.subheader("Marketing & Digital Skills")

        skills = [
            "Search Engine Optimization (SEO)",
            "App Store Optimization (ASO)",
            "Google Ads",
            "Inbound Marketing",
            "Email Marketing",
            "Social Media Marketing",
            "Content Strategy",
            "Brand Communication",
            "Market Research",
            "Consumer Insights"
        ]

        for skill in skills:
            st.markdown(f"- {skill}")

        st.subheader("Productivity Tools")

        tools = [
            "Microsoft Word",
            "Microsoft Excel",
            "Microsoft PowerPoint",
            "Google Analytics",
            "Google Search Console",
            "Canva"
        ]

        for tool in tools:
            st.markdown(f"- {tool}")

    with c2:

        st.subheader("Professional Skills")

        professional = [
            "Communication",
            "Presentation Skills",
            "Teamwork",
            "Leadership",
            "Problem Solving",
            "Creative Thinking",
            "Analytical Thinking",
            "Time Management",
            "Adaptability",
            "Decision Making",
            "Project Coordination"
        ]

        for skill in professional:
            st.markdown(f"- {skill}")

        st.subheader("Technical Skills - Developing")

        technical = [
            "Python",
            "GitHub",
            "Streamlit",
            "Generative AI",
            "AI Workflows",
            "Data Analytics"
        ]

        for skill in technical:
            st.markdown(f"- {skill}")

    st.caption(
        "Keep only the skills and tools that you can confidently demonstrate."
    )


# ==================================================
# 5. EXPERIENCE
# ==================================================

elif page == "Experience":

    heading(
        "LEARNING THROUGH WORK",
        "Professional Experience",
        "My internship, campus and leadership experiences."
    )

    project_card(
        "SEO Intern - Acharya Ganesh",
        "INTERNSHIP",
        "Worked on local SEO, keyword research, on-page and off-page optimisation, content optimisation and online search visibility.",
        "SEO research and optimisation activities, including exposure to Google Analytics and Google Search Console.",
        ["SEO", "Keyword Research", "Google Analytics", "Search Console"]
    )

    project_card(
        "Social Media Content Creation - Acharya Ganesh",
        "PRACTICAL EXPERIENCE",
        "Created trend-based content, planned product shoots for Instagram and participated on camera in reels.",
        "Content ideas, product-shoot planning and on-camera communication.",
        ["Instagram", "Content Creation", "Reels", "Brand Communication"]
    )

    project_card(
        "Social Media Intern - Caterspoint / Saladspoint",
        "SOCIAL MEDIA EXPERIENCE",
        "Worked on social media content and brand communication, including Instagram posts, reels, captions and creative concepts.",
        "Social media content and campaign support for the brands. Confirm exact dates and responsibilities against your certificate.",
        ["Social Media", "Instagram", "Reels", "Content Strategy"]
    )

    project_card(
        "Student Campus Ambassador - Internshala",
        "CAMPUS ROLE",
        "Promoted Internshala opportunities and programmes among students through campus and online outreach.",
        "Peer outreach, communication and student engagement.",
        ["Outreach", "Communication", "Student Engagement"]
    )

    project_card(
        "Student Coordinator - United College of Education",
        "LEADERSHIP EXPERIENCE",
        "Coordinated student activities and academic events, communicated student concerns and supported seminars and workshops.",
        "Student-faculty coordination, event support and participation management.",
        ["Leadership", "Coordination", "Event Support", "Teamwork"]
    )


# ==================================================
# 6. PROJECTS
# ==================================================

elif page == "Projects":

    heading(
        "SELECTED WORK",
        "Projects & Case Studies",
        "Academic projects, business research and practical applications."
    )

    project_card(
        "Flight Delay Analytics - Data Analytics Capstone",
        "DATA ANALYTICS | TEAM 5",
        "Analysed more than 2.3 million US domestic flight records from September to December 2025 to understand flight delays, identify patterns and develop operational recommendations.",
        "My documented contribution: Sections 6.1-6.4, covering simple and multiple regression models, interpretation and what-if predictions.",
        ["Python", "Regression", "Data Analytics", "Business Recommendations"]
    )

    st.markdown(
        "[View Flight Delay Analytics GitHub Repository](https://github.com/vishonikachoudhary-pixel/Team5-DAM-Capstone-Flight-Delays)"
    )

    project_card(
        "Noorish - NoorFit AI-assisted Fit Solution",
        "AI & BUSINESS INNOVATION | TEAM PROJECT",
        "A proposed AI-assisted fitting solution for an Instagram-first clothing brand. Customers follow guided camera steps and receive a fit card for the tailoring team. The concept includes photo checks, measurement rules, confidence scoring and human review.",
        "Team project. Add your exact individual slide, research or prototype contribution before presenting it as your personal achievement.",
        ["AI Workflow", "Customer Experience", "Prototype", "Human-in-the-loop"]
    )

    st.markdown(
        "[View NoorFit Prototype](https://claude.ai/artifact/46HzjLXWsmDeUAryyKfnRR)"
    )

    project_card(
        "Starbucks India - AI for Business Capstone",
        "AI & BUSINESS | LEARNING TEAM 06",
        "A decision-support concept focused on improving store operational profitability while maintaining customer experience. The project uses an Insights-Problem-Evidence-Solution approach.",
        "Team project exploring AI assistant concepts, managerial decision support and evidence-based recommendations. Add your exact individual contribution.",
        ["Artificial Intelligence", "Business Strategy", "Decision Support", "Research"]
    )

    project_card(
        "Brand Positioning Audit - Zara, H&M and UNIQLO",
        "MARKETING | STP ANALYSIS",
        "A comparative fashion-apparel audit using segmentation, targeting and positioning, price architecture, store environment, product assortment and brand communication.",
        "Comparative brand analysis and strategic positioning assessment.",
        ["STP", "Brand Positioning", "Market Research", "Retail Analysis"]
    )

    project_card(
        "The Bean Room - Consumer Journey Mapping",
        "MARKETING | CUSTOMER EXPERIENCE",
        "A consumer journey analysis focused on college-student experience, discovery, seating, ambience, service and reasons to revisit. The project identifies customer pain points and improvement opportunities.",
        "Team project. Add the specific customer research, journey mapping or recommendations you personally completed.",
        ["Customer Journey", "Consumer Insights", "Service Experience"]
    )

    st.markdown("---")

    st.subheader("Project Evidence")

    st.write("""
    Supporting reports, presentations, screenshots, prototypes
    and working links can be added to this section as project
    evidence becomes available.
    """)


# ==================================================
# 7. AI & FUTURE OF WORK
# ==================================================

elif page == "AI & Future of Work":

    heading(
        "FUTURE-READY LEARNING",
        "AI & Future of Work",
        "Understanding how artificial intelligence is transforming business and workplaces."
    )

    st.markdown("""
    My learning journey focuses on understanding how emerging
    technologies can improve business processes, support
    decision-making and create new professional opportunities.

    I believe that AI should complement human intelligence,
    creativity and judgement rather than replace responsible
    human decision-making.
    """)

    topics = [
        (
            "Generative AI",
            "Using AI tools for research, brainstorming, content development and productivity."
        ),
        (
            "Agentic Workflows",
            "Understanding how connected tools and automated steps can support repeatable workflows."
        ),
        (
            "Human-AI Collaboration",
            "Combining AI capabilities with human judgement, verification and accountability."
        ),
        (
            "GitHub & Version Control",
            "Managing project files, maintaining versions and sharing code."
        ),
        (
            "Streamlit Applications",
            "Building and publishing interactive Python-based applications."
        ),
        (
            "Data-informed Decision Making",
            "Using data and evidence to support business recommendations."
        )
    ]

    for title, description in topics:

        st.markdown(f"""
        <div class="project-card">
        <h3>{title}</h3>
        <p class="muted">{description}</p>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("My Practical Learning")

    st.info("""
    I will showcase my course assignments, AI workflows,
    GitHub repositories, Streamlit applications, team projects,
    testing results and individual contributions here.
    """)


# ==================================================
# 8. CERTIFICATES
# ==================================================

elif page == "Certificates":

    heading(
        "PROFESSIONAL DEVELOPMENT",
        "Certificates & Achievements",
        "My learning credentials and professional development."
    )

    certificates = [
        "Digital Marketing Course",
        "Digital Productivity Course",
        "E-Business Course",
        "Showcase Your Business Skills"
    ]

    for certificate in certificates:

        st.markdown(f"""
        <div class="project-card">
        <h3>{certificate}</h3>
        <p class="muted">
        Add the certificate PDF or verification link here.
        </p>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("AI & Future of Work Certifications")

    st.write("""
    Add your LinkedIn Learning certificates after completing
    the required courses:

    - Agentic Workflows
    - GitHub
    - Streamlit
    - Persistent-data Tools
    """)

    st.caption(
        "Only display certificates that you have actually completed."
    )


# ==================================================
# 9. RESUME & CONTACT
# ==================================================

elif page == "Resume & Contact":

    heading(
        "LET'S CONNECT",
        "Resume & Contact",
        "Thank you for visiting my professional portfolio."
    )

    st.markdown("""
    I am always interested in learning opportunities,
    meaningful collaborations and professional connections.

    Feel free to connect with me.
    """)

    st.subheader("My Resume")

    if CV_FILE.exists():

        with open(CV_FILE, "rb") as file:

            st.download_button(
                label="Download Prachi Singh's CV",
                data=file,
                file_name="Prachi_Singh_CV.pdf",
                mime="application/pdf"
            )

    else:

        st.warning(
            "Please upload Prachi_Singh_CV.pdf to your GitHub repository."
        )

    st.markdown("---")

    st.subheader("Contact Information")

    st.write("**Email:** singhprachi0530@gmail.com")

    st.write("**LinkedIn:** https://www.linkedin.com/in/prachi-singh-203116256/")

    st.write("**GitHub:** https://github.com/singhprachi0530-hub")

    st.caption(
        "Replace the contact placeholders with your actual details."
    )


# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#987260; padding:20px;">
    <b>PRACHI SINGH</b><br>
    Professional E-Portfolio | 2026<br>
    Built with Streamlit
</div>
""", unsafe_allow_html=True)
