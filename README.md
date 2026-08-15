# Resume Screening Agent

A Streamlit-based resume screening application that evaluates a candidate's resume against a given job description.

The application automatically extracts information from the candidate's resume, checks CGPA eligibility, identifies job-related skills, compares the candidate's skills with the requirements in the job description, and generates an overall match score.

## Features

- Upload candidate resume in PDF format
- Automatically extract resume text
- Extract candidate CGPA from the resume
- Check CGPA eligibility against the required CGPA
- Analyze the job description dynamically
- Identify technical skills required by the job description
- Identify soft skills required by the job description
- Compare job requirements with candidate skills
- Display matched skills
- Display missing skills
- Identify relevant projects, internships, and work experience
- Calculate an overall match score out of 100
- Provide Strong Match, Moderate Match, or Low Match recommendation
- Display candidate strengths and skills to improve
- Provide a candidate summary

## How It Works

1. The recruiter enters the Job Description.
2. The recruiter uploads the candidate's resume in PDF format.
3. The application extracts the text from the resume.
4. The candidate's CGPA is extracted from the resume.
5. The CGPA is compared with the minimum required CGPA.
6. Skills mentioned in the Job Description are identified.
7. The identified skills are compared with the skills present in the resume.
8. Matched and missing skills are displayed.
9. The application checks whether relevant job skills are present in the candidate's projects, internships, or experience.
10. An overall match score is calculated.
11. A final recommendation is displayed.

## Scoring

| Category | Maximum Score |
|---|---:|
| Technical Skills | 60 |
| Soft Skills | 20 |
| Relevant Experience | 20 |
| **Total** | **100** |

### Technical Skills

Technical skill score is calculated based on how many technical skills required by the Job Description are found in the candidate's resume.

### Soft Skills

Soft skill score is calculated based on the soft skills required by the Job Description and whether they are present in the candidate's resume.

### Relevant Experience

Relevant experience is evaluated by checking whether skills required by the Job Description are connected with the candidate's projects, internships, or work experience.

The application does not treat an unrelated skill as relevant experience simply because that skill appears somewhere in the resume.

## Match Recommendation

| Score | Recommendation |
|---:|---|
| 75–100 | Strong Match |
| 50–74 | Moderate Match |
| 0–49 | Low Match |

## CGPA Eligibility

The application extracts the candidate's CGPA from the resume and compares it with the minimum CGPA specified by the recruiter.

For example:

- Candidate CGPA: 7.93
- Required CGPA: 7.50
- Result: Eligible

CGPA eligibility is based on the information extracted from the candidate's resume.

## Dynamic Job Description Matching

The application is designed to work with different job descriptions.

For example, an IT job description may contain:

- C++
- Python
- SQL
- Database
- Software Development
- Data Analysis
- Problem Solving

An ECE-related job description may contain:

- C
- C++
- Embedded Systems
- IoT
- Microcontrollers
- Electronics
- Communication
- Sensors

The application identifies the relevant requirements from the entered Job Description instead of using one fixed result for every job.

## Technologies Used

- Python
- Streamlit
- PyPDF
- Regular Expressions
- Resume Text Processing
- Rule-based Skill Matching

## Project Structure

```text
resume-screening-agent/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
│
└── data/
