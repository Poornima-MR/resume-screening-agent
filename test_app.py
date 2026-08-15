from app import (
    extract_cgpa,
    skill_found,
    get_experience_text,
    calculate_match
)


def test_extract_cgpa():
    resume_text = "Education\nB.E. Electronics and Communication Engineering\nCGPA: 7.93"
    assert extract_cgpa(resume_text) == 7.93


def test_extract_cgpa_cumulative():
    resume_text = "Cumulative GPA: 8.25"
    assert extract_cgpa(resume_text) == 8.25


def test_skill_found():
    resume_text = "I have knowledge of Python, SQL and C++."
    
    assert skill_found("python", resume_text)
    assert skill_found("sql", resume_text)
    assert skill_found("c++", resume_text)
    assert not skill_found("java", resume_text)


def test_skill_found_c():
    resume_text = "Programming Languages: C, C++"
    
    assert skill_found("c", resume_text)


def test_get_experience_text():
    resume_text = """
    Projects

    Autonomous Delivery Robot
    Developed an IoT based delivery robot using ESP32 and RFID.

    Resume Screening Agent
    Developed a Python based resume screening application.

    Education

    B.E. Electronics and Communication Engineering
    """
    
    experience = get_experience_text(resume_text)

    assert "autonomous delivery robot" in experience
    assert "resume screening agent" in experience
    assert "education" not in experience


def test_calculate_match():
    job_description = """
    We are looking for a Graduate Engineer with knowledge of
    C++, Python, SQL, IoT, communication and teamwork.
    """

    resume_text = """
    Projects

    IoT Autonomous Delivery Robot
    Developed an IoT based delivery robot using C++, SQL and communication.

    Skills

    C++
    Python
    SQL
    IoT
    Communication
    Teamwork

    Education

    B.E. Electronics and Communication Engineering
    """

    result = calculate_match(job_description, resume_text)

    score = result[0]
    technical_score = result[1]
    soft_score = result[2]
    experience_score = result[3]
    matched_technical = result[4]
    recommendation = result[9]

    assert score >= 0
    assert technical_score >= 0
    assert soft_score >= 0
    assert experience_score >= 0

    assert "python" in matched_technical
    assert "sql" in matched_technical
    assert "iot" in matched_technical

    assert recommendation in [
        "Strong Match",
        "Moderate Match",
        "Low Match"
    ]
