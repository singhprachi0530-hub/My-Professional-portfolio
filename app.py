import streamlit as st
from pathlib import Path
import textwrap

# Fix indented HTML strings so Streamlit renders them as HTML, not code.
_original_markdown = st.markdown

def markdown_with_dedent(body, *args, **kwargs):
    if isinstance(body, str) and kwargs.get("unsafe_allow_html", False):
        body = textwrap.dedent(body).strip()
    return _original_markdown(body, *args, **kwargs)

st.markdown = markdown_with_dedent

# ============================================================
# PRACHI SINGH | PROFESSIONAL E-PORTFOLIO
# Upload app.py, profile.webp and Prachi_Singh_CV.pdf
# into the ROOT of your GitHub repository.
# ============================================================

st.set_page_config(
    page_title="Prachi Singh | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).parent
PROFILE = ROOT / "profile.webp"
CV_FILE = ROOT / "Prachi_Singh_CV.pdf"

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root { --ink:#35231f; --muted:#75645d; --cream:#f7f2ec; --sand:#e8d9cc; --accent:#9b705c; }
.stApp { background: #fbf9f6; color: var(--ink); }
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.block-container { max-width: 1180px; padding-top: 2.1rem; padding-bottom: 4rem; }
h1,h2,h3 { color: var(--ink); font-family: 'Playfair Display', serif !important; }
h1 { letter-spacing: -1px; }
[data-testid="stSidebar"] { background: #f1e8df; border-right: 1px solid #e3d5ca; }
[data-testid="stSidebar"] * { color: #3d2a25 !important; }
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #3d2a25 !important;
}
div.stButton > button, div.stDownloadButton > button {
    border-radius: 999px; border: 1px solid #9b705c; background: #9b705c;
    color: white; padding: .55rem 1.1rem;
}
div.stButton > button:hover, div.stDownloadButton > button:hover {
    background: #765342; color: white; border-color: #765342;
}
.hero {
    background: linear-gradient(120deg,#f0e4d9,#fbf8f4);
    border: 1px solid #e6d8cd; border-radius: 24px; padding: 2.5rem;
}
.eyebrow { text-transform: uppercase; letter-spacing: 3px; font-size: .75rem;
           font-weight: 700; color: #987260; }
.hero-title { font-family: 'Playfair Display',serif; font-size: clamp(2.3rem,5vw,4.5rem);
              line-height: 1.04; color: #35231f; margin: .5rem 0; }
.hero-sub { color: #705e56; font-size: 1.05rem; line-height: 1.8; }
.section-kicker { color:#987260; text-transform:uppercase; letter-spacing:2px;
                  font-size:.72rem; font-weight:700; }
.card {
    background:#fff; border:1px solid #eadfd6; border-radius:18px;
    padding:1.25rem 1.35rem; margin-bottom:.8rem; min-height:150px;
}
.card h3 { margin-top:0; font-size:1.25rem; }
.muted { color:#766760; font-size:.92rem; line-height:1.65; }
.tag {
    display:inline-block; background:#f2e8df; color:#765342; border-radius:999px;
    padding:.28rem .65rem; font-size:.76rem; margin:.15rem .2rem .15rem 0;
}
.quote {
    border-left:4px solid #b68e78; padding:.7rem 1rem; background:#f7f0e9;
    border-radius:0 12px 12px 0; color:#5e4940;
}
hr { border-color:#eadfd6; }
a { color:#8b604d !important; }
[data-testid="stMetric"] { background:#fff; border:1px solid #eadfd6; padding:1rem; border-radius:14px; }
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    if PROFILE.exists():
        st.image(str(PROFILE), width=170)
    st.markdown("## PRACHI SINGH")
    st.caption("PGDM | BUSINESS • MARKETING • AI")
    st.markdown("---")
    page = st.radio(
        "EXPLORE MY PORTFOLIO",
        ["Home", "About Me", "Education", "Skills", "Experience",
         "Projects", "AI & Future of Work", "Certificates", "Resume & Contact"],
        label_visibility="visible"
    )
    st.markdown("---")
    st.caption("Curious mind. Creative soul. Future-ready professional.")

# ---------- REUSABLE HELPERS ----------
def heading(kicker, title, intro=None):
    st.markdown(f'<div class="section-kicker">{kicker}</div>', unsafe_allow_html=True)
    st.title(title)
    if intro:
        st.markdown(f'<p class="muted">{intro}</p>', unsafe_allow_html=True)

def project_card(title, category, description, role, tools=None, link=None, link_label="View project"):
    tools = tools or []
    st.markdown(f"""
    <div class="card">
      <div class="section-kicker">{category}</div>
      <h3>{title}</h3>
      <p class="muted">{description}</p>
      <p><b>My documented role / focus:</b> <span class="muted">{role}</span></p>
      <div>{''.join([f'<span class="tag">{t}</span>' for t in tools])}</div>
    </div>
    """, unsafe_allow_html=True)
    if link:
        st.markdown(f"[{link_label}]({link})")

# ---------- HOME ----------
if page == "Home":
    left, right = st.columns([1.55, 1], gap="large")
    with left:
        st.markdown("""
        <div class="hero">
          <div class="eyebrow">MY PROFESSIONAL E-PORTFOLIO</div>
          <div class="hero-title">Prachi Singh</div>
          <div class="hero-sub"><b>PGDM | Business | Digital Marketing | AI</b></div>
          <p class="hero-sub">
          Curious mind. Creative soul. Future-ready professional.<br>
          I enjoy understanding people, exploring business challenges and
          turning ideas into thoughtful, practical solutions.
          </p>
        </div>
        """, unsafe_allow_html=True)
        st.write("")
        st.markdown("""
        I am a management professional-in-training with an academic foundation
        in business and hands-on exposure to SEO, social media content,
        consumer research, brand positioning and data analytics.

        This portfolio brings together my education, experience, selected
        projects and learning journey.
        """)
        if CV_FILE.exists():
            with open(CV_FILE, "rb") as f:
                st.download_button("↓ Download my CV", f, file_name="Prachi_Singh_CV.pdf",
                                   mime="application/pdf")
    with right:
        if PROFILE.exists():
            st.image(str(PROFILE), use_container_width=True)
        else:
            st.info("Add your portrait as **profile.webp** in the GitHub repository root.")
    st.markdown("---")
    st.markdown("### A little about my journey")
    c1, c2, c3 = st.columns(3)
    c1.metric("Academic foundation", "BBA")
    c2.metric("Current programme", "PGDM")
    c3.metric("Areas of interest", "Marketing + AI")
    st.markdown('<div class="quote">“This portfolio is not just my work — it is my journey of learning, creating and growing.”</div>',
                unsafe_allow_html=True)

# ---------- ABOUT ----------
elif page == "About Me":
    heading("PROFILE", "Who am I?",
            "A management student who believes every experience is an opportunity to learn, create and grow.")
    st.markdown("""
    I am **Prachi Singh**, currently pursuing a Post Graduate Diploma in
    Management (PGDM). I completed my BBA from United College of Education,
    Greater Noida, affiliated with GGSIPU.

    My interests include brand management, digital marketing, consumer and
    market insights, business strategy and the practical use of technology.
    My internships and academic projects have helped me build an understanding
    of how brands communicate, how customers make decisions and how data can
    support business recommendations.

    I value curiosity, consistency, clear communication and thoughtful
    problem-solving. I am keen to keep developing the skills needed to work
    at the intersection of business, marketing and emerging technology.
    """)
    st.subheader("What motivates me")
    a, b = st.columns(2)
    with a:
        st.markdown('<div class="card"><h3>What I bring</h3><p class="muted">Creative and analytical thinking · Communication · Teamwork · Ownership · Adaptability</p></div>', unsafe_allow_html=True)
    with b:
        st.markdown('<div class="card"><h3>Where I want to grow</h3><p class="muted">Brand management · Marketing strategy · Consumer insights · Data-informed decisions · AI-enabled work</p></div>', unsafe_allow_html=True)

# ---------- EDUCATION ----------
elif page == "Education":
    heading("ACADEMIC JOURNEY", "Education",
            "My academic background and the foundations behind my management learning.")
    st.markdown("""
    <div class="card"><div class="section-kicker">2026–Present · Ongoing</div>
    <h3>Post Graduate Diploma in Management (PGDM)</h3>
    <p class="muted">Fortune Institute of International Business (FIIB), New Delhi</p></div>
    <div class="card"><div class="section-kicker">2022–2025</div>
    <h3>Bachelor of Business Administration (BBA)</h3>
    <p class="muted">United College of Education, Greater Noida · GGSIPU<br><b>CGPA: 8.88</b></p></div>
    <div class="card"><div class="section-kicker">2022</div>
    <h3>Class XII · CBSE</h3><p class="muted">DAV Public School · Score: 9.00 (as listed in submitted CV)</p></div>
    <div class="card"><div class="section-kicker">2020</div>
    <h3>Class X · CBSE</h3><p class="muted">DAV Public School · Score: 8.94 (as listed in submitted CV)</p></div>
    """, unsafe_allow_html=True)

# ---------- SKILLS ----------
elif page == "Skills":
    heading("CAPABILITIES", "Skills & strengths",
            "A combination of business, marketing, digital and interpersonal skills that I am continuing to develop.")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Marketing & digital")
        for x in ["Search Engine Optimization (SEO)","App Store Optimization (ASO)",
                  "Google Ads","Inbound & Email Marketing","Social Media Marketing",
                  "Facebook, Instagram, X/Twitter & LinkedIn","Content Strategy & Creation"]:
            st.markdown(f"- {x}")
        st.subheader("Productivity tools")
        for x in ["Microsoft Word","Microsoft Excel","Microsoft PowerPoint",
                  "Google Analytics","Google Search Console"]:
            st.markdown(f"- {x}")
    with c2:
        st.subheader("Professional strengths")
        for x in ["Communication & presentation","Teamwork & collaboration","Leadership",
                  "Problem-solving","Adaptability","Time management","Project coordination",
                  "Strategic thinking","Creative & analytical thinking","Decision-making"]:
            st.markdown(f"- {x}")
        st.subheader("Areas currently developing")
        for x in ["Python & data analytics","GitHub & version control",
                  "Streamlit app development","Generative AI & AI workflows"]:
            st.markdown(f"- {x}")
    st.caption("Please keep only tools and skills you can confidently explain or demonstrate.")

# ---------- EXPERIENCE ----------
elif page == "Experience":
    heading("LEARNING THROUGH WORK", "Experience",
            "Selected internship, campus and leadership experiences.")
    project_card("SEO Intern — Acharya Ganesh", "INTERNSHIP · JUNE–NOVEMBER 2024",
                 "Worked on local SEO, keyword research, on-page and off-page optimisation, content optimisation and search visibility.",
                 "SEO research and optimisation activities; Google Analytics and Google Search Console exposure.",
                 ["SEO","Keyword research","Google Analytics","Search Console"])
    project_card("Social Media Content Creation — Acharya Ganesh", "PRACTICAL EXPERIENCE",
                 "Created trend-based content, planned product shoots for Instagram and participated on camera in reels.",
                 "Content ideas, product-shoot planning and on-camera communication.",
                 ["Instagram","Content creation","Reels","Brand communication"])
    project_card("Social Media Intern — Caterspoint / Saladspoint", "SOCIAL MEDIA · MARCH–JUNE 2026 (AS LISTED IN PORTFOLIO DRAFT)",
                 "Created social media content for brand promotion, including Instagram posts, reels, captions and creative concepts for Caterspoint and Saladspoint.",
                 "Social media content and campaign support. Confirm the exact dates and role wording against your internship certificate before final submission.",
                 ["Social media","Instagram","Reels","Content strategy"])
    project_card("Student Campus Ambassador — Internshala", "CAMPUS ROLE · APRIL–MAY 2024",
                 "Promoted Internshala opportunities and programmes among students through campus and online outreach.",
                 "Peer outreach and guidance for students exploring internship opportunities.",
                 ["Outreach","Communication","Student engagement"])
    project_card("Student Coordinator — United College of Education", "LEADERSHIP · MAY 2023–MAY 2025",
                 "Coordinated student activities and academic events, communicated student concerns and supported seminars and workshops.",
                 "Student-faculty coordination, participation management and event support.",
                 ["Coordination","Leadership","Event support","Team management"])
    st.info("If you have a separate Caterspoint / Saladspoint internship certificate or confirmed work dates, add it here as a separate experience. It is not included as a verified CV entry in this version.")

# ---------- PROJECTS ----------
elif page == "Projects":
    heading("SELECTED WORK", "Projects & case studies",
            "A selection of academic and applied projects. Team projects are identified as team work; individual responsibilities are stated only where documented.")
    project_card("Flight Delay Analytics — Major Data Analytics Capstone",
                 "DATA ANALYTICS · TEAM 5",
                 "Analysed more than 2.3 million US domestic flight records (September–December 2025) to understand when, where and why delays occur, and recommend where an airline Operations Control Centre could place buffers.",
                 "My documented contribution: Sections 6.1–6.4 — simple and multiple regression models, interpretation and what-if predictions.",
                 ["Python","Regression","Data analytics","Business recommendations"],
                 "https://github.com/vishonikachoudhary-pixel/Team5-DAM-Capstone-Flight-Delays",
                 "View team GitHub repository")
    project_card("Noorish — NoorFit AI-assisted Fit Solution",
                 "AI & BUSINESS INNOVATION · TEAM PROJECT",
                 "Designed a low-friction concept for an Instagram-first clothing brand: customers open a link, follow guided camera steps and receive a fit card for the tailoring team. The proposed workflow combines photo checks, measurement rules, confidence scoring and human review.",
                 "Portfolio summary of the team solution. Add your precise slide / prototype contribution before presenting this as an individual achievement.",
                 ["AI-assisted workflow","Customer experience","Prototype","Human-in-the-loop"],
                 "https://claude.ai/artifact/46HzjLXWsmDeUAryyKfnRR",
                 "Open NoorFit prototype")
    project_card("Starbucks India — AI for Business Capstone",
                 "AI & BUSINESS · LEARNING TEAM 06",
                 "A decision-support concept focused on improving store operational profitability while maintaining customer experience. The work follows an Insights–Problem–Evidence–Solution structure and emphasises verified evidence and managerial review.",
                 "Team project. The submitted deck compares four AI assistant concepts and presents a manager-facing decision-support approach. Add your exact personal tasks before claiming a specific contribution.",
                 ["AI in business","Decision support","Evidence synthesis","Governance"])
    project_card("Brand Positioning Audit — Zara, H&M & UNIQLO",
                 "MARKETING / STP ANALYSIS",
                 "A comparative fashion-apparel audit at Ambience Mall, Vasant Kunj, using segmentation, targeting and positioning (STP), price architecture, store environment, product assortment and communication cues.",
                 "Comparative brand analysis and strategic positioning assessment. The report identifies Zara with trend-led fashion, H&M with accessible fashion and UNIQLO with functional everyday clothing.",
                 ["STP","Brand positioning","Market research","Retail analysis"])
    project_card("The Bean Room — Consumer Journey Mapping",
                 "MARKETING / CUSTOMER EXPERIENCE",
                 "A consumer journey analysis of a café, focused on college-student experience, discovery, seating, ambience, service and reasons to revisit. The report turns observed pain points into practical improvement opportunities.",
                 "Team report / project. Add the specific customer research, journey mapping or recommendations you personally completed.",
                 ["Customer journey","Consumer insights","Service experience","Recommendations"])
    st.markdown("---")
    st.subheader("Add more project evidence")
    st.write("For each project, upload a report, presentation, screenshots or a working link in your GitHub repository. Do not upload confidential client or customer information.")

# ---------- AI & FUTURE OF WORK ----------
elif page == "AI & Future of Work":
    heading("FUTURE-READY LEARNING", "AI & Future of Work",
            "My learning journey in understanding how AI can support people, teams and business decisions.")
    st.markdown("""
    This section will grow as I complete the course. I am using it to document
    practical learning, not just list AI tools.
    """)
    topics = [
        ("Generative AI","Using AI tools to brainstorm, organise information and improve first drafts while checking the output."),
        ("Agentic workflows","Understanding how connected steps and tools can support repeatable workflows."),
        ("Human oversight","Keeping people responsible for verification, judgement, privacy and final decisions."),
        ("GitHub & version control","Maintaining project files, documenting changes and sharing code."),
        ("Streamlit","Building and publishing simple interactive Python applications."),
        ("Data-informed decisions","Using analysis and evidence to support business recommendations.")
    ]
    for title, desc in topics:
        st.markdown(f'<div class="card"><h3>{title}</h3><p class="muted">{desc}</p></div>', unsafe_allow_html=True)
    st.info("Add your course practicals here as you complete them: screenshots, repository links, app links, short reflections and your individual contribution.")

# ---------- CERTIFICATES ----------
elif page == "Certificates":
    heading("PROFESSIONAL DEVELOPMENT", "Certificates & achievements",
            "Courses and learning credentials listed in my submitted CV.")
    for cert in ["Digital Marketing Course","Digital Productivity Course",
                 "E-Business Course","Showcase Your Business Skills"]:
        st.markdown(f'<div class="card"><h3>{cert}</h3><p class="muted">Add the certificate PDF or a verification link in the repository to make this credential clickable.</p></div>', unsafe_allow_html=True)
    st.subheader("Course certificates to add")
    st.write("When completed, add your LinkedIn Learning certificates for agentic workflows, GitHub, Streamlit and persistent-data tools.")
    st.caption("Only label a certificate as completed after you have earned it and can provide evidence.")

# ---------- RESUME & CONTACT ----------
elif page == "Resume & Contact":
    heading("LET'S CONNECT", "Resume & contact",
            "For professional opportunities, project conversations and collaborations.")
    if CV_FILE.exists():
        st.success("Your CV is available to download.")
        with open(CV_FILE, "rb") as f:
            st.download_button("Download Prachi Singh's CV", f,
                               file_name="Prachi_Singh_CV.pdf",
                               mime="application/pdf")
    else:
        st.warning("Upload your CV to the repository root as Prachi_Singh_CV.pdf to enable the download button.")
    st.markdown("### Contact details")
    st.write("**Email:** singhprachi0530@gmail.com")
    st.write("**LinkedIn:** https://www.linkedin.com/in/prachi-singh-203116256/")
    st.write("**GitHub:** https://github.com/singhprachi0530-hub")
    st.caption("Edit these three lines in app.py with your real contact details before publishing.")

st.markdown("---")
st.caption("© Prachi Singh · Professional E-Portfolio · Built with Streamlit")
