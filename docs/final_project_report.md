# SkillPath AI

## An Explainable Machine Learning-Based Student Skill Gap Analysis and Career Guidance System

### Final Project Report

**Project Domain:** Artificial Intelligence and Machine Learning

**Programming Language:** Python

**Dataset Size:** 500 Student Records

**Machine Learning Algorithm:** K-Means Clustering

**Development Environment:** Visual Studio Code

---

## 1. Abstract

SkillPath AI is a Python-based student skill gap analysis and career guidance system designed to help students understand their current technical skill levels and identify areas that need improvement.

The system compares student self-assessments with predefined career skill requirements and calculates a skill match score. It identifies skill gaps, assigns improvement priorities, and provides learning suggestions.

The project also analyzes a dataset containing 500 student records to identify common technical skills, career aspirations, student challenges, support requirements, and preferred learning methods.

An exploratory K-Means clustering module groups students based on their self-reported technical skills. The system also includes career-specific insights, progress tracking, data visualizations, and student skill group exploration.

Machine learning experiments were conducted to evaluate career aspiration prediction. However, the tested models did not outperform the baseline model. Therefore, reliable career prediction is not claimed as a feature of the current system.

The main objective of SkillPath AI is to provide explainable skill gap analysis and practical career development guidance.

## 2. Introduction

### 2.1 Background

In today's technology-driven world, students need different technical skills to prepare for their desired careers. However, many students are not fully aware of the skills required for particular job roles or the areas in which they need improvement.

Understanding the difference between existing skills and career requirements can help students plan their learning more effectively.

SkillPath AI is developed to address this problem through skill assessment, skill gap identification, dataset analysis, and career guidance.

### 2.2 Problem Statement

Students often face difficulties in identifying their technical skill gaps and understanding which skills they should improve for their desired careers.

Existing career guidance approaches may not always provide clear, skill-based improvement suggestions.

Therefore, a system is needed that can:
- Assess students' current technical skills.
- Compare skills with predefined career requirements.
- Identify missing or insufficient skills.
- Suggest suitable learning and improvement activities.
- Analyze common student needs using available data.

### 2.3 Project Objectives

The main objectives of SkillPath AI are:

1. To assess students' current technical skill levels.
2. To identify skill gaps for selected career paths.
3. To calculate a career skill match percentage.
4. To provide prioritized learning suggestions.
5. To analyze student skills and career aspirations using a dataset.
6. To explore student skill groups using K-Means clustering.
7. To provide career-specific insights and student support recommendations.
8. To maintain assessment history and track student progress.

### 2.4 Project Scope

The current prototype focuses on technical career guidance through Python-based analysis.

It supports four career paths:
- Python Developer
- Data Analyst
- Web Developer
- Software Developer

The system also performs dataset-based analysis on 500 student records.

The project is intended as an educational guidance prototype and does not guarantee employment, career suitability, or accurate career aspiration prediction.

## 3. System Requirements and Technologies Used

### 3.1 Hardware Requirements

- Computer or Laptop
- Minimum 4 GB RAM
- Minimum 1 GHz Processor
- At least 500 MB free storage
- Keyboard and Monitor

### 3.2 Software Requirements

- Operating System: Windows 10/11
- Programming Language: Python 3.x
- Code Editor: Visual Studio Code
- Version Control: Git and GitHub

### 3.3 Python Libraries

| Library | Purpose |
|---|---|
| Pandas | Dataset handling and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Scikit-learn | Machine learning and clustering |
| Openpyxl | Excel file handling |

### 3.4 Development Tools

**Visual Studio Code:** Used for writing, editing, and executing Python programs.

**Git:** Used for tracking code changes and version control.

**GitHub:** Used for hosting and maintaining the project source code.

**Python Virtual Environment:** Used to manage project-specific Python libraries and dependencies.

### 3.5 Programming Technologies

The project is developed using Python and uses CSV and Excel files for data storage and analysis.

The system follows a modular programming structure, where different Python files handle assessment, guidance, dataset analysis, clustering, and visualization.

## 4. System Architecture and Working Methodology

### 4.1 System Architecture

SkillPath AI follows a modular Python-based architecture. Each module performs a specific task, and the main application coordinates the overall workflow.

The major components are:

1. **User Interface Module:** Accepts student details, career selection, and skill-level inputs through a command-line interface.
2. **Skill Assessment Module:** Collects and evaluates students' current technical skill levels.
3. **Skill Gap Analysis Module:** Compares current skill levels with predefined career requirements.
4. **Recommendation Module:** Generates improvement priorities and learning suggestions.
5. **Progress Tracking Module:** Saves assessment records and compares previous and current progress.
6. **Dataset Analysis Module:** Analyzes student skills, career aspirations, challenges, and support requirements.
7. **Machine Learning Module:** Performs exploratory K-Means clustering and evaluates career aspiration prediction experiments.
8. **Visualization Module:** Generates charts to present dataset patterns and clustering results.

### 4.2 Working Methodology

The system follows these steps:

**Step 1: Student Input**

The student enters their name and selects a career from the available options.

**Step 2: Career Requirements**

The system loads the predefined technical skills and required proficiency levels for the selected career.

**Step 3: Skill Assessment**

The student enters their current proficiency level for each required skill.

The proficiency levels are:

- 1 - Beginner
- 2 - Intermediate
- 3 - Advanced

**Step 4: Skill Gap Identification**

The system compares each current skill level with its required level.

If the current level is equal to or greater than the required level, the requirement is considered met. Otherwise, the skill is identified as needing improvement.

**Step 5: Skill Match Calculation**

The skill match percentage is calculated using:

Skill Match (%) = (Number of Requirements Met / Total Required Skills) * 100

**Step 6: Learning Recommendations**

The system assigns improvement priorities and provides suggestions for skills that need improvement.

**Step 7: Progress Tracking**

Assessment details are saved so that students can view their previous assessments and track changes in their skill levels.

**Step 8: Dataset-Based Insights**

The system analyzes available student records to display career-specific skill patterns, common challenges, support requirements, and preferred learning methods.

**Step 9: Student Skill Clustering**

K-Means clustering groups students according to their self-reported technical skill combinations. The Student Skill Group Explorer displays the characteristics of each group.

### 4.3 Skill Match Example

Suppose a career requires four skills and a student meets three of them.

Skill Match = (3 / 4) × 100

Skill Match = 75%

Therefore, the student's skill match score is 75%.

## 5. Dataset Description and Data Preprocessing

### 5.1 Dataset Overview

SkillPath AI uses a publicly available student skill gap analysis dataset obtained from Mendeley Data.

Dataset details:

- Dataset Name: Student Skill Gap Analysis
- Authors: Bindu Garg, Shristi Saini, Nehaa Acharya, Yash Madaan, Kanishka Verma
- Published: 28 April 2025
- Total Records: 500
- Original Columns: 14
- License: Creative Commons Attribution 4.0 (CC BY 4.0)
- DOI: 10.17632/rv6scbpd7v.1

Dataset Source:
https://doi.org/10.17632/rv6scbpd7v.1

### 5.2 Dataset Attributes

The cleaned dataset contains 12 columns, including:

1. Year
2. Current Course
3. Technical Skills
4. Programming Languages
5. Rating
6. Soft Skills
7. Projects
8. Job Role Aspiration
9. Challenges Faced
10. Career Support Needed
11. Preferred Learning Method
12. Rating.1

### 5.3 Data Preprocessing

The original dataset was examined and cleaned before analysis.

The preprocessing activities included:

1. Checking the dataset structure and column names.
2. Checking for duplicate records.
3. Removing name and email columns from the working dataset.
4. Removing unnecessary spaces from text values.
5. Standardizing text formatting.
6. Converting rating values into numeric format.
7. Checking missing values.
8. Saving the cleaned dataset separately.

### 5.4 Preprocessing Results

| Parameter | Result |
|---|---:|
| Original Records | 500 |
| Original Columns | 14 |
| Exact Duplicate Rows | 0 |
| Cleaned Records | 500 |
| Cleaned Columns | 12 |
| Missing Values | 0 |
| Direct Name/Email Columns in Cleaned Data | 0 |

### 5.5 Data Privacy

The original dataset and student-level records are kept locally and are not included in the public GitHub repository.

The cleaned dataset excludes direct name and email columns. However, this does not guarantee complete anonymization because combinations of student attributes may still be identifying.

### 5.6 Dataset Limitations

- The dataset contains only 500 records.
- Technical skills are self-reported.
- Self-reported skills may not represent actual technical proficiency.
- Dataset patterns should not be treated as verified industry requirements.
-The meaning of the second rating field (rating.1) could not be confirmed. Therefore, it was excluded from the current prediction experiments.

## 6. Machine Learning Algorithms and Experiments

### 6.1 K-Means Clustering

K-Means is an unsupervised machine learning algorithm used to group similar data points into clusters.

In SkillPath AI, K-Means is used to group students based on their self-reported technical skills.

#### Implementation Steps

1. Load the cleaned student dataset.
2. Extract the technical skills column.
3. Convert skill lists into numerical features using MultiLabelBinarizer.
4. Test different cluster counts from K=2 to K=5.
5. Evaluate clustering quality using the Silhouette Score.
6. Select the cluster count with the highest score.
7. Apply K-Means clustering.
8. Generate cluster summaries and visualizations.

#### Clustering Results

| Number of Clusters (K) | Silhouette Score |
|---|---:|
| 2 | 0.1417 |
| 3 | 0.1463 |
| 4 | 0.1329 |
| 5 | 0.1218 |

The highest score was obtained with K=3. Therefore, three clusters were selected for exploration.

#### Cluster Distribution

| Cluster | Students | Percentage |
|---|---:|---:|
| Cluster 1 | 172 | 34.4% |
| Cluster 2 | 202 | 40.4% |
| Cluster 3 | 126 | 25.2% |

The silhouette score is relatively low, indicating weak separation between the groups. Therefore, clustering is treated as exploratory analysis rather than a reliable classification of students.

### 6.2 Career Aspiration Prediction Experiments

Additional experiments were conducted to investigate whether machine learning models could predict students' job role aspirations.

The target variable was job_role_aspiration.

#### Experiment 1: TF-IDF and Logistic Regression

- Input features: Technical Skills and Programming Languages.
- Text representation: TF-IDF.
- Classification algorithm: Logistic Regression.
- Training and testing split: 80:20.
- Test accuracy: 19%.

#### Experiment 2: Extended Feature Model

Additional features were included:

- Technical Skills
- Programming Languages
- Soft Skills
- Current Course
- Projects

TF-IDF was used for text features and One-Hot Encoding for categorical features.

Test accuracy: 15%.

#### Model Comparison

Five-fold cross-validation was used to compare the models.

| Model | Average Accuracy |
|---|---:|
| Baseline | 18.6% |
| Experiment 1 | 17.0% |
| Experiment 2 | 14.6% |

### 6.3 Experimental Conclusion

The tested prediction models did not outperform the baseline model.

Therefore, the project does not claim reliable career aspiration prediction.

The experiments demonstrate the importance of evaluating machine learning models instead of assuming that a model performs well.

The main system focuses on rule-based skill gap analysis, explainable recommendations, dataset insights, and exploratory clustering.

## 7. System Modules and Features

SkillPath AI is divided into multiple modules to make the application organized and maintainable.

### 7.1 Main Application Module

File: `src/main.py`

Responsibilities:
- Displays the main menu.
- Accepts student details.
- Provides career selection.
- Coordinates the assessment and guidance modules.

### 7.2 Skill Assessment Module

Responsibilities:
- Loads career skill requirements.
- Accepts current skill levels.
- Compares current and required levels.
- Calculates skill match percentage.

### 7.3 Student Guidance Module

File: `src/student_guidance.py`

Responsibilities:
- Identifies skills requiring improvement.
- Displays current skill levels and priorities.
- Provides recommended learning actions.

### 7.4 Career Insights Module

File: `src/career_insights.py`

Responsibilities:
- Displays career-specific dataset insights.
- Shows reported skills associated with selected career categories.
- Displays available career categories when no exact match is found.

### 7.5 Student Needs Analysis Module

File: `src/student_needs_analysis.py`

Responsibilities:
- Analyzes common student challenges.
- Identifies career support requirements.
- Displays preferred learning methods.
- Provides dataset-level support recommendations.

### 7.6 Dataset Analysis and Visualization Modules

Responsibilities:
- Analyze student skill distributions.
- Generate career skill patterns.
- Create charts and visual summaries.
- Explore relationships in the dataset.

### 7.7 Student Skill Clustering Module

File: `src/student_skill_clustering.py`

Responsibilities:
- Converts self-reported skills into numerical features.
- Applies K-Means clustering.
- Evaluates cluster counts using silhouette scores.
- Generates cluster assignments and summaries.

### 7.8 Student Skill Group Explorer

File: `src/explore_skill_groups.py`

Responsibilities:
- Displays available skill groups.
- Shows the number and percentage of students in each group.
- Displays the top five reported technical skills for a selected group.

### 7.9 Progress Tracking Module

Responsibilities:
- Saves student assessment records.
- Displays previous assessment history.
- Compares current and previous skill levels.
- Shows changes in skill match scores.

## 8. Results and Discussion

### 8.1 Skill Assessment Results

The system successfully evaluates student skills against predefined career requirements.

For example, in a Software Developer assessment:

- Total required skills: 7
- Requirements met: 6
- Requirements needing improvement: 1
- Skill Match Score: 85.71%

The system identifies skill gaps and provides improvement suggestions based on the selected career requirements.

### 8.2 Dataset Analysis Results

The dataset contains 500 student records.

The analysis identifies:

- Technical skills reported by students.
- Career aspirations.
- Common student challenges.
- Career support requirements.
- Preferred learning methods.

The analysis helps identify common patterns in the available student data.
**Dataset Visualization Results**

The following visualizations present the distribution of career aspirations and technical skills reported by students.


**Figure 8.1: Career Distribution**

![Career Distribution](../visualizations/career_distribution.png)

**Figure 8.2: Technical Skills Distribution**

![Technical Skills](../visualizations/technical_skills.png)

**Figure 8.3: Career-Specific Skill Patterns**

![Career Skill Patterns](../visualizations/career_skill_patterns.png)

### 8.3 Student Support Analysis

The most frequently reported challenges were:

| Challenge | Students |
|---|---:|
| No networking opportunities | 112 |
| Interview anxiety | 104 |
| Lack of experience | 102 |
| Difficulty in resume building | 93 |
| Limited guidance | 89 |

Most requested career support:

| Support Required | Students |
|---|---:|
| Resume workshops | 145 |
| Mentorship programs | 134 |
| Technical skill training | 115 |
| Internship opportunities | 106 |

### 8.4 Student Skill Clustering Results

The K-Means module successfully grouped 500 student records into three exploratory skill groups.

- Cluster 1: 172 students
- Cluster 2: 202 students
- Cluster 3: 126 students

The Student Skill Group Explorer allows users to inspect the reported skill patterns of each group.

**Figure 8.4: Student Skill Clusters**

![Student Skill Clusters](../visualizations/student_skill_clusters.png)

The visualization shows the distribution of students across the three exploratory clusters based on their reported technical skills.

### 8.5 Application Testing Results

The following application features were tested:

| Test Case | Result |
|---|---|
| New Skill Assessment | Passed |
| Previous Progress | Passed |
| Invalid Main Menu Choice | Passed |
| Invalid Skill Level | Passed |
| Invalid Career Selection | Passed |
| Assessment Saving | Passed |
| Career Guidance | Passed |
| Career-Specific Insights | Passed |
| Student Support Insights | Passed |
| Student Skill Group Explorer | Passed |

### 8.6 Discussion

The results demonstrate that SkillPath AI can identify skill gaps, calculate skill match scores, provide learning suggestions, track assessment history, and analyze student dataset patterns.

The clustering module provides an exploratory view of student skill combinations.

However, the prediction experiments did not outperform the baseline model. The results should therefore be interpreted carefully, and the system should not be considered a validated career prediction tool.


## 9. Limitations and Future Scope

### 9.1 Project Limitations

The current version of SkillPath AI has the following limitations:

1. The dataset contains only 500 student records.
2. Technical skills are self-reported and may not reflect actual proficiency.
3. Career skill requirements are predefined and may not cover every industry requirement.
4. The clustering results show relatively weak separation between groups.
5. Career aspiration prediction experiments did not outperform the baseline model.
6. The current application uses a command-line interface.
7. Dataset-based career insights depend on the available career categories.

### 9.2 Future Scope

The project can be improved in several ways:

1. Develop a graphical user interface or web application.
2. Include more diverse and reliable student datasets.
3. Improve career skill requirements using updated industry standards.
4. Explore better methods for skill gap analysis.
5. Improve clustering quality with suitable features and algorithms.
6. Integrate verified learning resources and courses.
7. Add detailed student progress reports.
8. Explore explainable recommendation techniques.

## 10. Conclusion

SkillPath AI was developed as a Python-based student skill gap analysis and career guidance prototype.

The system assesses students' technical skills, compares them with predefined career requirements, identifies skill gaps, calculates skill match percentages, and provides learning suggestions.

It also analyzes a dataset of 500 student records to understand reported technical skills, career aspirations, student challenges, support requirements, and preferred learning methods.

The K-Means clustering module provides an exploratory analysis of student skill combinations. Additional prediction experiments were conducted, but the tested models did not outperform the baseline model.

Overall, SkillPath AI demonstrates how programming, data analysis, and machine learning techniques can be combined to support student skill development through explainable analysis and practical guidance.

## 11. IEEE Base Paper and References

### 11.1 IEEE Base Paper

The following research paper was selected as the reference paper for the SkillPath AI project.

**Paper Title:** AI-Powered Skill Gap Analysis and Career Path Recommendation System Using Hybrid Semantic and Ontology-Based Matching

**Authors:** Abishek Narayan V and Dr. A. Rajalakshmi

**Publisher:** IEEE

**Conference:** 2026 International Conference on Data Science and Business Systems (ICDSBS)

**Publication Year:** 2026

**DOI:** 10.1109/ICDSBS69077.2026.11634695

**IEEE Document Number:** 11634695

### 11.2 Relevance of the Base Paper

The selected research paper focuses on AI-powered skill gap analysis and career path recommendations using semantic matching and ontology-based techniques.

It provides a research foundation for understanding how technology can be used to identify skill gaps and support career guidance.

SkillPath AI follows a simpler implementation approach using predefined skill requirements, rule-based skill gap analysis, dataset analysis, and exploratory machine learning.

The project is inspired by the problem domain of the research paper but does not claim to reproduce its complete methodology.

### 11.3 Dataset Reference

Garg, B., Saini, S., Acharya, N., Madaan, Y., and Verma, K., "Student Skill Gap Analysis," Mendeley Data, published April 28, 2025.

DOI: https://doi.org/10.17632/rv6scbpd7v.1

License: Creative Commons Attribution 4.0 International (CC BY 4.0).

### 11.4 Technical References

1. Python Documentation: https://docs.python.org/3/
2. Pandas Documentation: https://pandas.pydata.org/docs/
3. NumPy Documentation: https://numpy.org/doc/
4. Matplotlib Documentation: https://matplotlib.org/stable/
5. Scikit-learn Documentation: https://scikit-learn.org/stable/
6. Git Documentation: https://git-scm.com/doc