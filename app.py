import streamlit as st
from pypdf import PdfReader
import re

# -----------------------------
# Resume text extraction
# -----------------------------

def extract_resume_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


# -----------------------------
# CGPA extraction
# -----------------------------

def extract_cgpa(resume_text):
    patterns = [
        r"cgpa\s*[:\-]?\s*(\d+(?:\.\d+)?)",
        r"c\.g\.p\.a\s*[:\-]?\s*(\d+(?:\.\d+)?)",
        r"cumulative\s+gpa\s*[:\-]?\s*(\d+(?:\.\d+)?)"
    ]

    for pattern in patterns:
        match = re.search(pattern, resume_text.lower())

        if match:
            return float(match.group(1))

    return None


# -----------------------------
# Skill matching
# -----------------------------

def skill_found(skill, text):

    skill = skill.lower()

    if skill == "c":
        return bool(re.search(r"\bc\b", text))

    pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

    return bool(re.search(pattern, text))


# -----------------------------
# Get project / experience text
# -----------------------------

def get_experience_text(resume_text):

    lines = resume_text.lower().splitlines()

    start_words = [
        "projects",
        "project",
        "internship",
        "internships",
        "experience",
        "work experience",
        "professional experience"
    ]

    stop_words = [
        "education",
        "skills",
        "technical skills",
        "certifications",
        "achievements",
        "languages",
        "interests",
        "personal details",
        "declaration"
    ]

    experience_text = []
    collecting = False

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if line in start_words:
            collecting = True
            continue

        if collecting and line in stop_words:
            collecting = False
            continue

        if collecting:
            experience_text.append(line)

    return " ".join(experience_text)


# -----------------------------
# Calculate screening result
# -----------------------------

def calculate_match(job_description, resume_text):

    job_lower = job_description.lower()
    resume_lower = resume_text.lower()

    skills = [
        "python", "c++", "c", "java", "sql", "mysql",
        "javascript", "html", "css", "pandas",
        "machine learning", "data analysis", "power bi",
        "database", "software development", "iot",
        "embedded systems", "arduino", "esp32", "matlab",
        "electronics", "testing", "debugging", "cloud",
        "aws", "azure", "firebase", "git", "github",
        "linux", "verilog", "vlsi", "microcontroller",
        "rfid", "sensors", "networking"
    ]

    soft_skills = [
        "communication",
        "teamwork",
        "problem solving",
        "leadership",
        "adaptability",
        "time management"
    ]

    required_skills = [
        skill for skill in skills
        if skill_found(skill, job_lower)
    ]

    required_soft = [
        skill for skill in soft_skills
        if skill_found(skill, job_lower)
    ]

    matched_technical = [
        skill for skill in required_skills
        if skill_found(skill, resume_lower)
    ]

    missing_technical = [
        skill for skill in required_skills
        if not skill_found(skill, resume_lower)
    ]

    matched_soft = [
        skill for skill in required_soft
        if skill_found(skill, resume_lower)
    ]

    missing_soft = [
        skill for skill in required_soft
        if not skill_found(skill, resume_lower)
    ]

    if required_skills:
        technical_score = round(
            len(matched_technical) / len(required_skills) * 60
        )
    else:
        technical_score = 60

    if required_soft:
        soft_score = round(
            len(matched_soft) / len(required_soft) * 20
        )
    else:
        soft_score = 20

    experience_text = get_experience_text(resume_text)

    related_experience = [
        skill for skill in required_skills
        if skill_found(skill, experience_text)
    ]

    if related_experience:
        experience_score = 20
    else:
        experience_score = 0

    score = (
        technical_score
        + soft_score
        + experience_score
    )

    if score >= 75:
        recommendation = "Strong Match"
    elif score >= 50:
        recommendation = "Moderate Match"
    else:
        recommendation = "Low Match"

    return (
        score,
        technical_score,
        soft_score,
        experience_score,
        matched_technical,
        missing_technical,
        matched_soft,
        missing_soft,
        related_experience,
        recommendation
    )


# -----------------------------
# Page configuration
# -----------------------------

st.set_page_config(
    page_title="Resume Screening Agent",
    page_icon="",
    layout="wide"
)


# -----------------------------
# Custom UI styling
# -----------------------------

st.markdown(
    """
    <style>

    .main-title {
        font-size: 36px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 17px;
        color: #666666;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 22px;
        font-weight: 650;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    .result-box {
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #dddddd;
        background-color: #fafafa;
        margin-bottom: 15px;
    }

    .score-number {
        font-size: 42px;
        font-weight: 700;
    }

    .score-label {
        font-size: 15px;
        color: #666666;
    }

    .skill-box {
        padding: 12px 15px;
        border-radius: 8px;
        border: 1px solid #dddddd;
        background-color: #fafafa;
        margin-bottom: 8px;
    }

    .summary-box {
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #dddddd;
        background-color: #fafafa;
        line-height: 1.7;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# Header
# -----------------------------

st.markdown(
    '<div class="main-title">Resume Screening Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Screen resumes against a job description using skills, CGPA and relevant experience.'
    '</div>',
    unsafe_allow_html=True
)


# -----------------------------
# Input section
# -----------------------------

left, right = st.columns(2)

with left:

    st.markdown(
        '<div class="section-title">Job Description</div>',
        unsafe_allow_html=True
    )

    job_description = st.text_area(
        "Paste the job description here:",
        height=220,
        placeholder=(
            "Example: We are looking for an ECE Graduate Engineer "
            "with C, C++, embedded systems, IoT, electronics, "
            "microcontroller and communication knowledge."
        ),
        label_visibility="collapsed"
    )


with right:

    st.markdown(
        '<div class="section-title">Candidate Resume</div>',
        unsafe_allow_html=True
    )

    resume_file = st.file_uploader(
        "Upload the candidate's resume",
        type=["pdf"]
    )

    required_cgpa = st.number_input(
        "Minimum Required CGPA",
        min_value=0.0,
        max_value=10.0,
        value=7.0,
        step=0.1
    )


st.markdown("<br>", unsafe_allow_html=True)

screen_button = st.button(
    "Screen Resume",
    use_container_width=True
)


# -----------------------------
# Screening
# -----------------------------

if screen_button:

    if not job_description.strip():

        st.warning("Please enter a job description.")

    elif resume_file is None:

        st.warning("Please upload a resume.")

    else:

        resume_text = extract_resume_text(resume_file)

        if not resume_text.strip():

            st.error(
                "Could not extract text from this PDF."
            )

        else:

            st.success(
                "Resume screened successfully."
            )

            # -----------------------------
            # CGPA
            # -----------------------------

            cgpa = extract_cgpa(resume_text)

            st.markdown(
                '<div class="section-title">Eligibility</div>',
                unsafe_allow_html=True
            )

            if cgpa is not None:

                if cgpa >= required_cgpa:

                    cgpa_eligible = True

                    st.success(
                        f"CGPA Eligible — {cgpa:.2f} / 10.00 "
                        f"(Required: {required_cgpa:.2f})"
                    )

                else:

                    cgpa_eligible = False

                    st.error(
                        f"CGPA Not Eligible — {cgpa:.2f} / 10.00 "
                        f"(Required: {required_cgpa:.2f})"
                    )

            else:

                cgpa_eligible = False

                st.warning(
                    "CGPA could not be found in the resume."
                )


            # -----------------------------
            # Calculate result
            # -----------------------------

            (
                score,
                technical_score,
                soft_score,
                experience_score,
                matched_technical,
                missing_technical,
                matched_soft,
                missing_soft,
                related_experience,
                recommendation
            ) = calculate_match(
                job_description,
                resume_text
            )


            # -----------------------------
            # Overall result
            # -----------------------------

            st.markdown(
                '<div class="section-title">Screening Result</div>',
                unsafe_allow_html=True
            )

            result_col1, result_col2 = st.columns([1, 2])

            with result_col1:

                st.markdown(
                    f"""
                    <div class="result-box">
                        <div class="score-number">{score}/100</div>
                        <div class="score-label">Overall Match Score</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with result_col2:

                if recommendation == "Strong Match":
                    st.success(
                        f"Recommendation: {recommendation}"
                    )

                elif recommendation == "Moderate Match":
                    st.info(
                        f"Recommendation: {recommendation}"
                    )

                else:
                    st.warning(
                        f"Recommendation: {recommendation}"
                    )


            # -----------------------------
            # Score cards
            # -----------------------------

            st.markdown(
                '<div class="section-title">Score Breakdown</div>',
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Technical Skills",
                    f"{technical_score}/60"
                )

            with col2:

                st.metric(
                    "Soft Skills",
                    f"{soft_score}/20"
                )

            with col3:

                st.metric(
                    "Relevant Experience",
                    f"{experience_score}/20"
                )


            # -----------------------------
            # Skills
            # -----------------------------

            st.markdown(
                '<div class="section-title">Skills Analysis</div>',
                unsafe_allow_html=True
            )

            skill_col1, skill_col2 = st.columns(2)

            with skill_col1:

                st.markdown("#### Matched Skills")

                matched = matched_technical + matched_soft

                if matched:

                    for skill in matched:
                        st.markdown(
                            f'<div class="skill-box">{skill.title()}</div>',
                            unsafe_allow_html=True
                        )

                else:

                    st.write(
                        "No matching skills found."
                    )

            with skill_col2:

                st.markdown("#### Missing Skills")

                missing = missing_technical + missing_soft

                if missing:

                    for skill in missing:
                        st.markdown(
                            f'<div class="skill-box">{skill.title()}</div>',
                            unsafe_allow_html=True
                        )

                else:

                    st.write(
                        "No major missing skills identified."
                    )


            # -----------------------------
            # Relevant experience
            # -----------------------------

            st.markdown(
                '<div class="section-title">Relevant Experience</div>',
                unsafe_allow_html=True
            )

            if related_experience:

                st.success(
                    "Relevant JD skills found in project/experience: "
                    + ", ".join(related_experience)
                )

            else:

                st.info(
                    "No directly relevant project or experience found."
                )


            # -----------------------------
            # Candidate summary
            # -----------------------------

            st.markdown(
                '<div class="section-title">Candidate Summary</div>',
                unsafe_allow_html=True
            )

            if cgpa_eligible:

                eligibility = "Eligible based on CGPA"

            else:

                eligibility = "Not eligible based on CGPA"


            strengths = (
                ", ".join(matched)
                if matched
                else "No matching skills found"
            )

            improvements = (
                ", ".join(missing)
                if missing
                else "None"
            )

            experience_summary = (
                ", ".join(related_experience)
                if related_experience
                else "No directly relevant experience found"
            )


            st.markdown(
                f"""
                <div class="summary-box">

                <b>Eligibility:</b> {eligibility}<br>

                <b>CGPA:</b>
                {f"{cgpa:.2f}" if cgpa is not None else "Not detected"}<br>

                <b>Overall Match:</b> {recommendation}<br>

                <b>Match Score:</b> {score}/100<br>

                <b>Strengths:</b> {strengths}<br>

                <b>Skills to Improve:</b> {improvements}<br>

                <b>Relevant Experience:</b> {experience_summary}

                </div>
                """,
                unsafe_allow_html=True
            )


            # -----------------------------
            # Final message
            # -----------------------------

            st.markdown("<br>", unsafe_allow_html=True)

            if cgpa_eligible and score >= 75:

                st.success(
                    "Candidate is eligible and shows a strong match for the job."
                )

            elif cgpa_eligible and score >= 50:

                st.info(
                    "Candidate is eligible with a moderate match for the job."
                )

            elif not cgpa_eligible:

                st.error(
                    "Candidate does not meet the required CGPA."
                )

            else:

                st.warning(
                    "Candidate may need improvement in the required areas."
                )


            # -----------------------------
            # Resume text
            # -----------------------------

            with st.expander("View Extracted Resume Text"):

                st.write(resume_text)