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

The current version of SkillPath AI is a Python-based prototype that combines rule-based skill gap analysis with dataset-based analysis and exploratory machine learning.

Implemented features include:

1. Student skill assessment and skill gap identification.
2. Career-specific skill requirements and improvement suggestions.
3. Student needs and career insights from dataset analysis.
4. Data visualization and career skill pattern analysis.
5. K-Means-based student skill clustering.
6. Student Skill Group Explorer.
7. Machine learning model comparison experiments.

The tested career aspiration prediction models did not outperform the baseline model. Therefore, reliable career prediction is not currently claimed as a project feature.

## 7. Future Enhancements

1. Explore and implement a suitable Machine Learning model.
2. Improve career recommendations using dataset-based analysis.
3. Develop more detailed student progress reports.
4. Add additional career paths and skill requirements.
5. Improve the user interface.

## Student Skill Clustering and Group Explorer

SkillPath AI includes an exploratory machine learning module that groups students according to their self-reported technical skills.

### Clustering Method

- Algorithm: K-Means Clustering
- Feature encoding: MultiLabelBinarizer
- Evaluation: Silhouette Score
- Number of groups selected: 3

The system tested different cluster counts and selected K=3 based on the highest silhouette score.

### Cluster Distribution

| Skill Group | Students | Percentage |
|---|---:|---:|
| Cluster 1 | 172 | 34.4% |
| Cluster 2 | 202 | 40.4% |
| Cluster 3 | 126 | 25.2% |
| Total | 500 | 100% |

### Student Skill Group Explorer

The `src/explore_skill_groups.py` module allows users to explore each skill group through a command-line menu.

It displays:
- Total students in each cluster.
- Percentage of students in each cluster.
- Top five reported technical skills in the selected cluster.

### Important Limitation

The clustering analysis is exploratory. The groups are based on self-reported technical skill combinations and do not represent career suitability, job readiness, or guaranteed career recommendations.

The selected three-cluster solution has a relatively low silhouette score, indicating that the groups are not strongly separated.

## Machine Learning Model Comparison

SkillPath AI includes experiments to evaluate whether student career aspirations can be predicted using available dataset features.

### Models and Experiments

Three approaches were compared:

1.Baseline Model - Most Frequent Classifier
2. Experiment 1 – TF-IDF with Logistic Regression
3. Experiment 2 – Extended features with TF-IDF and One-Hot Encoding

### 5-Fold Cross-Validation Results

| Model | Average Accuracy |
|---|---:|
| Baseline | 18.6% |
| Experiment 1 | 17.0% |
| Experiment 2 | 14.6% |

### Conclusion

The experiments showed that the tested machine learning models did not outperform the baseline model.

Therefore, career aspiration prediction is not treated as a reliable feature of SkillPath AI.

The main focus of the project remains explainable skill gap analysis, skill improvement suggestions, career-specific insights, and exploratory student skill clustering.

### Model Limitations

- The dataset contains only 500 student records.
- Career aspirations may not be accurately predicted from the available features.
- Self-reported skills may not represent actual proficiency.
- More diverse and reliable data would be required for better predictive performance.