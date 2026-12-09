import os

import streamlit as st
from dotenv import load_dotenv
from fpdf import FPDF
from google import genai

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"

st.set_page_config(page_title="AI Resume Builder", page_icon="📄", layout="wide")


def clean(text):
    """Make text safe for the PDF's built-in font (Latin-1 only)."""
    replacements = {
        "\u2013": "-",
        "\u2014": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "-",
        "\u2026": "...",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text.encode("latin-1", "replace").decode("latin-1")


def build_pdf(name, contact, summary, skills, education, projects, experience):
    pdf = FPDF()
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    def section(title):
        pdf.ln(3)
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 7, title.upper(), new_x="LMARGIN", new_y="NEXT")
        y = pdf.get_y()
        pdf.line(15, y, 195, y)
        pdf.ln(2)
        pdf.set_font("Helvetica", "", 10)

    def bullets(text):
        for line in text.splitlines():
            if line.strip():
                pdf.multi_cell(0, 5, "- " + clean(line.strip()), new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 10, clean(name), new_x="LMARGIN", new_y="NEXT")
    if contact:
        pdf.set_font("Helvetica", "", 10)
        pdf.multi_cell(0, 5, clean(contact), new_x="LMARGIN", new_y="NEXT")

    if summary.strip():
        section("Summary")
        pdf.multi_cell(0, 5, clean(summary.strip()), new_x="LMARGIN", new_y="NEXT")

    if skills.strip():
        section("Skills")
        skill_list = ", ".join(s.strip() for s in skills.split(",") if s.strip())
        pdf.multi_cell(0, 5, clean(skill_list), new_x="LMARGIN", new_y="NEXT")

    if education.strip():
        section("Education")
        pdf.multi_cell(0, 5, clean(education.strip()), new_x="LMARGIN", new_y="NEXT")

    if projects.strip():
        section("Projects")
        bullets(projects)

    if experience.strip():
        section("Experience")
        bullets(experience)

    return bytes(pdf.output())


def generate_summary():
    skills = st.session_state.get("skills", "")
    education = st.session_state.get("education", "")
    projects = st.session_state.get("projects", "")
    experience = st.session_state.get("experience", "")

    if not API_KEY:
        st.session_state["ai_error"] = "API key not found. Check your .env file."
        return

    if not (skills.strip() or education.strip() or projects.strip() or experience.strip()):
        st.session_state["ai_error"] = "Please fill Skills, Education or Projects first."
        return

    prompt = (
        "Write a professional resume summary of 3 sentences for a fresher "
        "engineering student. Use simple, confident language. Do not use "
        "first-person pronouns like 'I'. Do not invent facts. Return only "
        "the summary text, nothing else.\n\n"
        f"Skills: {skills}\n"
        f"Education: {education}\n"
        f"Projects: {projects}\n"
        f"Experience: {experience}\n"
    )

    try:
        client = genai.Client(api_key=API_KEY)
        response = client.models.generate_content(model=MODEL, contents=prompt)
        st.session_state["summary"] = response.text.strip()
        st.session_state["ai_error"] = ""
    except Exception as e:
        st.session_state["ai_error"] = f"AI error: {e}"


st.title("📄 AI Resume Builder")
st.caption("Fill your details, let AI write your summary, preview and download your resume.")

left, right = st.columns(2)

with left:
    st.subheader("Your Details")
    name = st.text_input("Full Name", key="name")
    email = st.text_input("Email", key="email")
    phone = st.text_input("Phone", key="phone")
    github = st.text_input("GitHub URL", key="github")
    linkedin = st.text_input("LinkedIn URL", key="linkedin")
    skills = st.text_input(
        "Skills (comma separated)",
        placeholder="Python, SQL, Machine Learning",
        key="skills",
    )
    education = st.text_area(
        "Education",
        placeholder="B.Tech CSE (AI), Pragati Engineering College, 2027",
        height=80,
        key="education",
    )
    projects = st.text_area("Projects (one per line)", height=120, key="projects")
    experience = st.text_area(
        "Experience / Internships (one per line)", height=100, key="experience"
    )

    st.divider()
    st.button("✨ Generate Summary with AI", on_click=generate_summary)
    if st.session_state.get("ai_error"):
        st.error(st.session_state["ai_error"])
    summary = st.text_area("Professional Summary", height=130, key="summary")

contact = " | ".join(x for x in [email, phone, github, linkedin] if x)

with right:
    st.subheader("Preview")
    if name:
        st.markdown(f"## {name}")
        if contact:
            st.markdown(contact)
        st.divider()

    if summary:
        st.markdown("### Summary")
        st.write(summary)

    if skills:
        st.markdown("### Skills")
        st.write(", ".join(s.strip() for s in skills.split(",") if s.strip()))

    if education:
        st.markdown("### Education")
        st.write(education)

    if projects.strip():
        st.markdown("### Projects")
        for line in projects.splitlines():
            if line.strip():
                st.markdown(f"- {line.strip()}")

    if experience.strip():
        st.markdown("### Experience")
        for line in experience.splitlines():
            if line.strip():
                st.markdown(f"- {line.strip()}")

    st.divider()
    if name.strip():
        pdf_bytes = build_pdf(name, contact, summary, skills, education, projects, experience)
        file_name = name.strip().replace(" ", "_") + "_Resume.pdf"
        st.download_button(
            "⬇️ Download Resume as PDF",
            data=pdf_bytes,
            file_name=file_name,
            mime="application/pdf",
        )
    else:
        st.info("Enter your name to enable the PDF download.")