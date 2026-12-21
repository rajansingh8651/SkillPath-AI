
# SkillPath AI - Student Skill Clustering Results

## 1. Objective

The objective was to group students based on their self-reported technical skills using the K-Means clustering algorithm.

## 2. Dataset

- Total student records: 500
- Unique technical skills: 8
- Input feature: technical_skills
- Feature encoding: MultiLabelBinarizer

## 3. Algorithm

K-Means Clustering was used to group students with similar reported technical skill combinations.

Different cluster counts from 2 to 5 were tested.

## 4. Evaluation

Silhouette Score was used to evaluate cluster separation.

| Number of Clusters | Silhouette Score |
|---|---:|
| 2 | 0.1417 |
| 3 | 0.1463 |
| 4 | 0.1329 |
| 5 | 0.1218 |

The highest score among the tested configurations was obtained with 3 clusters.

## 5. Cluster Analysis

### Cluster 1
- Students: 172
- Top reported skills: Cybersecurity, Blockchain, Cloud Computing, SQL, Machine Learning.

### Cluster 2
- Students: 202
- Top reported skills: Python, Cybersecurity, SQL, Java, Data Analysis.

### Cluster 3
- Students: 126
- Top reported skills: Java, Machine Learning, Cloud Computing, SQL, Data Analysis.

## 6. Observations

1. Three clusters achieved the highest Silhouette Score among the tested configurations.
2. Python was reported by all students in Cluster 2.
3. Java was reported by all students in Cluster 3.
4. Cluster 1 showed higher counts for Cybersecurity, Blockchain and Cloud Computing.
5. The relatively low Silhouette Score indicates weak separation between clusters.

## 7. Limitations

- Skills are self-reported.
- Only technical skill combinations were used.
- The clusters do not represent verified career suitability.
- The low Silhouette Score limits confidence in the separation of groups.

## 8. Conclusion

K-Means clustering identified three exploratory student skill groups.

However, the low Silhouette Score indicates that the groups are not strongly separated. Further evaluation and experimentation are required before using these clusters for student recommendations.
