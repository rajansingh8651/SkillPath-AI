# SkillPath AI

### An Explainable Machine Learning-Based Student Skill Gap Analysis and Career Guidance System

SkillPath AI is a Python-based student skill gap analysis and career guidance project. It helps students understand the skills required for selected career paths, identify areas for improvement, and explore learning suggestions.

The system compares students' self-assessed skill levels with predefined career requirements, calculates a skill match percentage, and provides improvement priorities.

It also analyzes an existing student dataset to explore career aspirations, technical skills, common challenges, and career support requirements. Exploratory machine learning techniques are used to study student skill patterns.

## Project Objectives

- Explore career-related skills.
- Assess students' current skill levels.
- Identify skill gaps and improvement priorities.
- Calculate skill match percentages.
- Provide personalized learning suggestions.
- Analyze student career preferences and support needs.
- Track progress across assessments.
- Explore student skill combinations using clustering.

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
16. Career Skill Pattern Analysis
17. Student Skill Clustering using K-Means
18. Student Skill Group Explorer
19. Machine Learning Model Comparison Experiments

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

Direct identifier columns, such as student names and email addresses, were removed during preprocessing.

**Important:** Dataset information is self-reported. It does not represent verified skill proficiency, actual placement outcomes, or confirmed industry skill requirements.

## Machine Learning and Data Analysis

The project includes exploratory machine learning experiments:

- K-Means clustering to explore student skill combinations.
- Silhouette score comparison to select the number of clusters.
- Logistic Regression for an exploratory career aspiration classification experiment.
- Dummy Classifier as a baseline model.
- Five-fold cross-validation for model comparison.
- PCA-based visualization of student skill clusters.

**Experimental limitations:**

The career aspiration classification experiments did not outperform the baseline model. The K-Means clustering results also showed weak separation between groups.

Therefore, these experiments are exploratory and the system should not be considered a validated career prediction tool.

The main career guidance functionality uses explainable, predefined skill requirements and rule-based skill gap analysis.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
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
│   └── career_skill_patterns.csv
│
├── docs/
│   ├── project_overview.md
│   ├── final_project_report.md
│   ├── ml_experiment_results.md
│   ├── clustering_results.md
│   └── screenshots/
│       ├── 01_main_menu.png
│       ├── 02_assessment_input.png
│       ├── 03_skill_gap_analysis.png
│       ├── 04_career_guidance.png
│       ├── 05_student_support.png
│       ├── 06_previous_progress.png
│       ├── 07_skill_group_explorer_cluster1.png
│       ├── 08_skill_group_explorer_cluster2.png
│       └── 09_skill_group_explorer_cluster3.png
│
├── src/
│   ├── main.py
│   ├── analyze_dataset.py
│   ├── career_insights.py
│   ├── career_skill_analysis.py
│   ├── career_skill_patterns.py
│   ├── check_privacy.py
│   ├── clean_dataset.py
│   ├── compare_models.py
│   ├── explore_skill_groups.py
│   ├── skill_analysis.py
│   ├── student_guidance.py
│   ├── student_needs_analysis.py
│   ├── student_skill_clustering.py
│   ├── test_csv.py
│   ├── train_model.py
│   ├── visualize_career_patterns.py
│   ├── visualize_clusters.py
│   └── visualize_dataset.py
│
├── visualizations/
│   ├── career_distribution.png
│   ├── technical_skills.png
│   ├── career_skill_patterns.png
│   └── student_skill_clusters.png
│
├── .gitignore
└── README.md
```

**Note:** Raw student data, cleaned student-level records, generated progress files, and cluster assignments are kept locally and excluded from GitHub to protect student information.

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/rajansingh8651/SkillPath-AI.git
cd SkillPath-AI
```

### 2. Create a Virtual Environment

```bash
py -m venv .venv
```

### 3. Activate the Virtual Environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

### 4. Install Required Libraries

```bash
py -m pip install pandas numpy scikit-learn matplotlib openpyxl
```

### 5. Run the Main Application

```bash
py src/main.py
```

### 6. Explore Student Skill Groups

```bash
py src/explore_skill_groups.py
```

Some dataset analysis and ML scripts require the locally available student dataset files.

## Project Documentation

- [Final Project Report](docs/final_project_report.md)
- [Project Overview](docs/project_overview.md)
- [ML Experiment Results](docs/ml_experiment_results.md)
- [Clustering Results](docs/clustering_results.md)
- [Application Screenshots](docs/screenshots/)

## Current Development Status

The current version combines:

- Rule-based skill gap analysis.
- Personalized career guidance.
- Student progress tracking.
- Dataset analysis and visualization.
- Exploratory machine learning experiments.

The system is an academic prototype. Its career requirements and recommendations are not validated industry standards.

## Future Enhancements

- Improve career recommendation methods using better datasets.
- Explore more suitable machine learning approaches.
- Improve student progress reports.
- Add additional career paths and skill requirements.
- Develop a user-friendly graphical interface.
- Explore more reliable ways to evaluate skill proficiency.

## Project Purpose

This project is being developed as part of BCA academic coursework to explore Python programming, data analysis, skill gap identification, career guidance, and machine learning.

## Dataset Source and Attribution

**Dataset Title:** Student Skill Gap Analysis

**Authors:** Bindu Garg, Shristi Saini, Nehaa Acharya, Yash Madaan, and Kanishka Verma.

**Published:** 28 April 2025

**Source:** [Mendeley Data](https://data.mendeley.com/datasets/rv6scbpd7v/1)

**DOI:** [10.17632/rv6scbpd7v.1](https://doi.org/10.17632/rv6scbpd7v.1)

**License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

**Modification:** The original dataset was cleaned for this project. Direct identifier columns, including student names and email addresses, were removed. The dataset is used for academic analysis and exploratory experiments.