
# SkillPath AI - Machine Learning Experiment Results

## 1. Objective

The objective of these experiments was to evaluate whether machine learning models could predict students' career aspirations using their reported technical skills and other available features.

## 2. Dataset Information

- Total records: 500
- Target variable: job_role_aspiration
- Input features:
  - technical_skills
  - programming_languages
  - soft_skills
  - current_course
  - projects

The dataset contains six career aspiration categories.

## 3. Models and Experiments

### Baseline Model

- Model: DummyClassifier
- Strategy: Most Frequent
- Purpose: Establish a basic accuracy benchmark.

### Experiment 1

- Model: TF-IDF Vectorizer + Logistic Regression
- Input features:
  - technical_skills
  - programming_languages

### Experiment 2

- Model: TF-IDF + One-Hot Encoding + Logistic Regression
- Input features:
  - technical_skills
  - programming_languages
  - soft_skills
  - current_course
  - projects

## 4. Evaluation Method

- Stratified 5-Fold Cross Validation
- Evaluation metric: Accuracy
- Standard deviation was used to observe variation across folds.

## 5. Results

| Experiment | Average Accuracy |
|---|---:|
| Baseline | 18.6% |
| Experiment 1 | 17.0% |
| Experiment 2 | 14.6% |

### Fold Results

Baseline: 18%, 18%, 19%, 19%, 19%

Experiment 1: 16%, 15%, 19%, 17%, 18%

Experiment 2: 13%, 18%, 15%, 13%, 14%

## 6. Observations

1. The baseline model achieved an average accuracy of 18.6%.
2. Experiment 1 achieved 17.0% accuracy.
3. Experiment 2 achieved 14.6% accuracy.
4. Neither experiment performed better than the baseline.
5. The current dataset and selected features are not sufficient to demonstrate reliable career aspiration prediction.

## 7. Limitations

- The dataset contains self-reported student information.
- Students may report multiple technical skills.
- Career aspirations do not necessarily represent actual career suitability.
- The dataset may not contain enough predictive information.
- The experiments do not establish reliable career prediction.

## 8. Conclusion

The experiments showed that the tested machine learning approaches did not outperform the baseline model.

Therefore, SkillPath AI will focus primarily on explainable skill gap analysis, career-related skill patterns, and personalized learning guidance.

Machine learning predictions will not be presented as reliable until better performance is demonstrated through appropriate evaluation.
