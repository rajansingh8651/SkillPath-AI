# SkillPath AI

### An Explainable Machine Learning-Based Student Skill Gap Analysis and Career Guidance System

SkillPath AI is a Python-based student career guidance project designed to help students identify skill gaps and understand the skills required for their selected career.

The system assesses students' current skill levels, compares them with predefined career requirements, calculates a skill match percentage, and provides personalized learning suggestions.

It also analyzes student dataset information to understand career preferences, technical skills, common challenges, and career support requirements.

## Project Objectives

- Help students explore career-related skills.
- Assess students' current skill levels.
- Identify skill gaps and improvement priorities.
- Calculate a skill match percentage.
- Provide personalized learning suggestions.
- Analyze student career preferences and support needs.
- Track student progress across assessments.

## Current Features

1. Career Selection
2. Required Skills Display
3. Student Skill Assessment
4. Input Validation
5. Skill Gap Analysis
6. Skill Match Percentage
7. Skill Priority Analysis
8. Personalized Learning Suggestions
9. Student Progress Tracking
10. Previous Assessment History
11. Personalized Career Guidance
12. Career-Specific Dataset Insights
13. Student Support Insights
14. Dataset Cleaning and Analysis
15. Data Visualization

## Career Options

- Python Developer
- Data Analyst
- Web Developer
- Software Developer

## Dataset

The project uses a student dataset containing 500 records.

It includes:
- Career aspirations
- Technical skills
- Programming languages
- Student challenges
- Career support requirements
- Preferred learning methods

Personal identifiers are removed from the cleaned dataset.

**Note:** Dataset information is self-reported and does not represent verified skill proficiency or actual placement outcomes.

## Technologies Used

- Python
- Pandas
- Matplotlib
- OpenPyXL
- Git
- GitHub
- Visual Studio Code

## Project Structure

```text
SkillPath_AI/
│
├── data/
│   ├── career_skills.csv
│   ├── cleaned_student_dataset.csv
│   └── student_progress.csv
│
├── docs/
│   └── project_overview.md
│
├── src/
│   ├── main.py
│   ├── student_guidance.py
│   ├── career_insights.py
│   ├── student_needs_analysis.py
│   ├── analyze_dataset.py
│   ├── clean_dataset.py
│   └── visualize_dataset.py
│
├── visualizations/
│
└── README.md
```

## How to Run

1. Clone this repository.
2. Open the project folder in VS Code.
3. Install the required libraries:

```bash
py -m pip install pandas matplotlib openpyxl
```

4. Run the project:

```bash
py src/main.py
```

## Current Development Status

The current version is a **rule-based Python prototype** with dataset analysis, personalized career guidance, and student progress tracking.

Machine Learning functionality is planned for a later development stage and has not yet been implemented.

## Future Enhancements

- Implement a suitable Machine Learning model.
- Improve dataset-based career recommendations.
- Generate detailed student progress reports.
- Add more career paths and skill requirements.
- Develop a user-friendly interface.

## Project Purpose

This project is being developed as part of BCA academic coursework to explore Python programming, data analysis, skill gap identification, career guidance, and machine learning.


### Dataset Source and Attribution

Dataset Title: Student Skill Gap Analysis

Authors: Bindu Garg, Shristi Saini, Nehaa Acharya, Yash Madaan, and Kanishka Verma.

Published: 28 April 2025

Source: [Mendeley Data](https://data.mendeley.com/datasets/rv6scbpd7v/1)

DOI: https://doi.org/10.17632/rv6scbpd7v.1

License: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

Modification: The original dataset was cleaned for this project. Direct identifier columns such as student names and email addresses were removed.