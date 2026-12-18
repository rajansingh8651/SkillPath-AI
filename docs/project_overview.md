# SkillPath AI

## Project Title
**SkillPath AI: An Explainable Machine Learning-Based Student Skill Gap Analysis and Career Guidance System**

## 1. Project Description
SkillPath AI is a student career guidance system designed to help students understand their skill gaps and improve their career readiness.

The system compares a student's current skill levels with the required skill levels for a selected career. It identifies missing skills, calculates a skill match percentage, assigns improvement priorities, and provides personalized learning suggestions.

It also uses a student dataset to analyze career preferences, technical skills, common challenges, career support requirements, and preferred learning methods.

## 2. Current Features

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

## 3. Dataset
The project uses a student dataset containing 500 records.

The dataset includes information about:
- Students' career aspirations
- Technical skills
- Programming languages
- Projects
- Challenges faced by students
- Career support requirements
- Preferred learning methods

Personal identifiers such as names and email addresses are removed from the cleaned dataset used for analysis.

**Note:** Dataset responses are self-reported and do not represent verified skill proficiency or actual placement outcomes.

## 4. Technologies Used
- Python
- Pandas
- Matplotlib
- OpenPyXL
- VS Code
- CSV and Excel datasets

## 5. Project Structure

```text
SkillPath_AI/
│
├── data/
│   ├── career_skills.csv
│   ├── cleaned_student_dataset.csv
│   └── student_progress.csv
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
├── docs/
│   └── project_overview.md
│
├── visualizations/
│
└── README.md
```

## 6. Current Development Status

The current version is a **rule-based Python prototype**.

It uses predefined career skill requirements and student self-assessments to identify skill gaps and generate recommendations.

Dataset analysis and visualization features have also been implemented.

Actual Machine Learning functionality is a planned development stage and has not yet been implemented.

## 7. Future Enhancements

1. Explore and implement a suitable Machine Learning model.
2. Improve career recommendations using dataset-based analysis.
3. Develop more detailed student progress reports.
4. Add additional career paths and skill requirements.
5. Improve the user interface.