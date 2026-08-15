# Resume Screening Agent

A Streamlit-based resume screening application that evaluates a candidate's resume against a given Job Description.

The application extracts information from the candidate's resume, checks CGPA eligibility, identifies job-related skills, compares the candidate's skills with the requirements in the Job Description, and generates an overall match score.

## Features

- Upload candidate resume in PDF format
- Automatically extract resume text
- Extract candidate CGPA from the resume
- Check CGPA eligibility against the required CGPA
- Analyze the Job Description dynamically
- Identify technical skills required by the Job Description
- Identify soft skills required by the Job Description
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
3. The application extracts the resume text.
4. The candidate's CGPA is extracted from the resume.
5. The CGPA is compared with the minimum required CGPA.
6. Skills mentioned in the Job Description are identified.
7. The identified skills are compared with the skills present in the resume.
8. Matched and missing skills are displayed.
9. The application checks whether required job skills are connected with the candidate's projects, internships, or work experience.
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

The technical skill score is calculated based on how many technical skills required by the Job Description are found in the candidate's resume.

### Soft Skills

The soft skill score is calculated based on the soft skills required by the Job Description and whether they are present in the candidate's resume.

### Relevant Experience

Relevant experience is evaluated by checking whether skills required by the Job Description are connected with the candidate's projects, internships, or work experience.

The application does not consider an unrelated skill as relevant experience simply because that skill appears somewhere in the resume.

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

The application works with different types of Job Descriptions.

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

The application identifies relevant requirements from the entered Job Description instead of using one fixed result for every job.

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

**Installation**
1. Clone the Repository
git clone https://github.com/Poornima-MR/resume-screening-agent.git
2. Open the Project Folder
cd resume-screening-agent
3. Create a Virtual Environment
python -m venv venv
4. Activate the Virtual Environment
Windows
venv\Scripts\activate
Linux / macOS
source venv/bin/activate
5. Install Required Packages
pip install -r requirements.txt

**## Requirements**
The project requires the following Python packages:
streamlit
pypdf

**Running the Application**
After installing the required packages, run:
streamlit run app.py
The Streamlit application will open in the browser.

**Example Job Description**
The application can be tested with different job descriptions.
Example:
We are looking for a Graduate Engineer to join our IT team.
The candidate should have knowledge of C++, Python, SQL,
database management, software development, data analysis,
and problem solving. Good teamwork, communication, and
adaptability skills are required. Candidates should have a
minimum CGPA of 7.50. Fresh graduates with relevant academic
projects, internships, or software development experience
are welcome.

The application dynamically identifies the requirements from the Job Description and compares them with the candidate's resume.

**Example Screening Output**
The application provides:
CGPA eligibility
Overall match score
Technical skill score
Soft skill score
Relevant experience score
Matched skills
Missing skills
Relevant experience
Candidate strengths
Skills to improve
Overall recommendation
Purpose

The purpose of this project is to demonstrate how resume screening can be automated using Python and rule-based text processing.
The system helps reduce the initial manual effort required to compare candidate resumes with job requirements and provides a structured screening result.

**Limitations**
Skill detection is based on text matching and predefined skill categories.
Resume wording can affect skill detection.
Resume formatting can affect extracted information.
The system does not replace human recruitment decisions.
The screening result should be treated as an initial screening aid.
Future Enhancements
Support for DOCX resumes
Advanced NLP-based skill extraction
Semantic similarity between resumes and Job Descriptions
Support for multiple resumes at once
Candidate ranking
Recruiter dashboard
Database storage
Improved project and experience relevance analysis
Deployment as a web application

**Author**
Poornima M R
Electronics and Communication Engineering
