
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CLUSTER_FILE = BASE_DIR / "data" / "student_skill_clusters.csv"
SUMMARY_FILE = BASE_DIR / "data" / "cluster_summary.csv"


def explore_skill_groups():

    try:
        clusters = pd.read_csv(CLUSTER_FILE)
        summary = pd.read_csv(SUMMARY_FILE)

        print("\n" + "=" * 55)
        print("          SKILLPATH AI")
        print("        STUDENT SKILL GROUP EXPLORER")
        print("=" * 55)

        print("\nTotal Students:", len(clusters))

        print("\nAvailable Skill Groups:")
        print("-" * 45)

        cluster_counts = clusters["Skill_Cluster"].value_counts().sort_index()

        for cluster, count in cluster_counts.items():
            percentage = (count / len(clusters)) * 100

            print(
                f"Cluster {cluster}: {count} students "
                f"({percentage:.1f}%)"
)

        while True:

            print("\nSelect a Skill Group:")
            print("1. Cluster 1")
            print("2. Cluster 2")
            print("3. Cluster 3")
            print("0. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "0":
                print("\nThank you for exploring SkillPath AI!")
                break

            if choice not in ["1", "2", "3"]:
                print("Invalid choice. Please select 0, 1, 2 or 3.")
                continue

            selected_cluster = int(choice)

            student_count = cluster_counts.get(selected_cluster, 0)

            skill_data = summary[
                summary["Cluster"] == selected_cluster
            ]

            print("\n" + "=" * 55)
            print(f"          CLUSTER {selected_cluster} INSIGHTS")
            print("=" * 55)

            percentage = (student_count / len(clusters)) * 100

            print(f"Percentage of Total Students: {percentage:.1f}%")
            print("\nTop Reported Technical Skills:")
            print("-" * 45)

            if skill_data.empty:
                print("No skill information available.")
            else:
                for _, row in skill_data.iterrows():
                    print(
                        f"{row['Skill']}: "
                        f"{int(row['Student_Count'])} students"
                    )

            print("\nNote: These groups are based on self-reported skills.")
            print("They do not indicate career suitability.")

            print("\n" + "=" * 55)

    except FileNotFoundError:
        print("Required clustering files were not found.")
        print("Please run student_skill_clustering.py first.")

    except Exception as error:
        print("Unable to explore student skill groups.")
        print("Details:", error)


if __name__ == "__main__":
    explore_skill_groups()
