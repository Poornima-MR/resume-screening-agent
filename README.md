# Resume Screening Agent

A Streamlit-based resume screening application that evaluates a candidate's resume against a given job description.

## Overview

The Resume Screening Agent helps screen candidates by comparing the skills, qualifications, and relevant experience mentioned in a job description with the information available in a candidate's resume.

The application extracts the resume text from a PDF, checks the candidate's CGPA eligibility, identifies required skills from the job description, compares them with the candidate's resume, and generates an overall match score.

## Features

- Upload candidate resume in PDF format
- Automatically extract resume text
- Extract CGPA from the resume
- Check CGPA eligibility against the required CGPA
- Identify technical skills required by the job description
- Identify soft skills required by the job description
- Compare job requirements with candidate skills
- Identify missing skills
- Identify relevant projects, internships, and work experience
- Generate an overall match score out of 100
- Provide Strong Match, Moderate Match, or Low Match recommendation
- Display candidate strengths
- Display skills that need improvement
- Provide a clear screening result for the recruiter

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
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Poornima-MR/resume-screening-agent.git
```

### 2. Open the Project Folder

```bash
cd resume-screening-agent
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

## Requirements

The application uses the following Python packages:

```text
streamlit
pypdf
```

## Running the Application

After installing the required packages, run:

```bash
streamlit run app.py
```

The Streamlit application will open in a web browser.

## How the Application Works

1. Enter or paste the Job Description.
2. Upload the candidate's resume in PDF format.
3. Enter the minimum required CGPA.
4. Click the **Screen Resume** button.
5. The application extracts the text from the resume.
6. The application extracts the candidate's CGPA from the resume.
7. The candidate's CGPA is checked against the required CGPA.
8. Skills mentioned in the Job Description are identified.
9. The identified skills are compared with the candidate's resume.
10. Matching and missing skills are displayed.
11. Relevant project or work experience is checked against the job requirements.
12. The application calculates the overall match score.
13. A recommendation is generated based on the final score.

## Scoring

The overall screening score is calculated out of 100.

| Category | Maximum Score |
|---|---:|
| Technical Skills | 60 |
| Soft Skills | 20 |
| Relevant Experience | 20 |
| **Total** | **100** |

### Recommendation

| Score | Recommendation |
|---|---|
| 75 - 100 | Strong Match |
| 50 - 74 | Moderate Match |
| Below 50 | Low Match |

## CGPA Screening

The candidate's CGPA is extracted directly from the uploaded resume.

The extracted CGPA is compared with the minimum CGPA specified for the job.

For example:

```text
Candidate CGPA: 7.93
Required CGPA: 7.50
Result: Eligible
```

The CGPA is used for eligibility screening and is separate from the skill match score.

## Skill Matching

The application identifies skills mentioned in the Job Description and checks whether those skills are present in the candidate's resume.

### Matched Skills

Skills that are required by the job and found in the candidate's resume.

### Missing Skills

Skills that are required by the job but are not found in the candidate's resume.

This allows recruiters and candidates to understand the strengths and skill gaps of the candidate.

## Relevant Experience

The application checks whether the candidate has relevant projects, internships, or work experience related to the skills required by the job description.

Only experience that is relevant to the job requirements is considered for the relevant experience score.

For example, if a job requires IoT and the candidate has an IoT project in the resume, that project can contribute to the relevant experience assessment.

## Limitations

- The system uses rule-based text matching.
- The result depends on the information available in the uploaded resume.
- Different wording for the same skill may not always be recognized.
- The current application primarily supports PDF resumes.
- The system does not replace human recruitment decisions.
- The screening result should be used as an initial screening aid rather than a final hiring decision.

## Future Improvements

Possible future improvements include:

- Natural Language Processing for better skill matching
- Semantic similarity between job descriptions and resumes
- Support for DOCX resumes
- More advanced experience analysis
- Improved recognition of different skill names and synonyms
- Machine learning-based candidate ranking
- Database storage for candidate screening results
- Recruiter dashboard and candidate comparison
- Deployment as a cloud-based recruitment application

## Use Case

The application can be used as an initial screening tool for:

- Graduate Engineer recruitment
- IT recruitment
- Electronics and Communication Engineering recruitment
- Internship screening
- Fresh graduate hiring
- Academic placement screening

## Author

**Poornima M R**

