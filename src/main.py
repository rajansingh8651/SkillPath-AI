import csv
from pathlib import Path


# ==========================================
# 1. LOAD AND VALIDATE CAREER SKILLS
# ==========================================

def load_career_skills():

    career_skills = {}

    file_path = Path(__file__).resolve().parent.parent / "data" / "career_skills.csv"

    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            required_columns = ["Career", "Skill", "Required_Level"]

            if not reader.fieldnames or not all(
                column in reader.fieldnames for column in required_columns
            ):
                raise ValueError("Missing or incorrect CSV columns.")

            for row in reader:

                career = row["Career"].strip()
                skill = row["Skill"].strip()

                if not career or not skill:
                    raise ValueError("Career or Skill name is empty.")

                level = int(row["Required_Level"])

                if level not in [1, 2, 3]:
                    raise ValueError("Skill level must be 1, 2 or 3.")

                if career not in career_skills:
                    career_skills[career] = {}

                if skill in career_skills[career]:
                    raise ValueError("Duplicate skill found in CSV.")

                career_skills[career][skill] = level

        if not career_skills:
            raise ValueError("CSV dataset is empty.")

    except FileNotFoundError:
        print("Error: Career skills dataset not found!")
        return {}

    except (ValueError, KeyError, csv.Error) as error:
        print("Error: Invalid career skills dataset!")
        print("Details:", error)
        return {}

    except OSError:
        print("Error: Unable to read career skills dataset!")
        return {}

    return career_skills


# Load dataset

career_skills = load_career_skills()

if not career_skills:
    print("Unable to start SkillPath AI.")
    raise SystemExit


# ==========================================
# 2. LEARNING SUGGESTIONS
# ==========================================

learning_suggestions = {
    "Python": "Learn functions, OOP and build Python projects.",
    "SQL": "Practice SELECT, JOIN, GROUP BY and subqueries.",
    "Git": "Learn Git commands and practice GitHub projects.",
    "DSA": "Practice arrays, strings, searching and sorting.",
    "Excel": "Learn formulas, charts and pivot tables.",
    "Statistics": "Study mean, median, probability and data analysis.",
    "HTML": "Learn HTML tags, forms and page structure.",
    "CSS": "Practice layouts, flexbox and responsive design.",
    "JavaScript": "Learn variables, functions, DOM and events."
}


# ==========================================
# 3. SKILL GAP FUNCTION
# ==========================================

def calculate_gap(required, current):

    if current < required:
        return "Needs Improvement"

    return "Requirement Met"


# ==========================================
# 4. SKILL PRIORITY FUNCTION
# ==========================================

def calculate_priority(required, current):

    gap = required - current

    if gap >= 2:
        return "High"

    elif gap == 1:
        return "Medium"

    return "Low"


# ==========================================
# 5. WELCOME MESSAGE
# ==========================================

print("================================")
print("          SkillPath AI")
print("================================")

print("Welcome to SkillPath AI!")
print("Your journey towards your career starts here.")


# ==========================================
# 6. CAREER SELECTION
# ==========================================

careers = list(career_skills.keys())

print("\nSelect Your Career:")

for index, career_name in enumerate(careers, start=1):
    print(f"{index}. {career_name}")


while True:

    choice = input(f"Enter your choice (1-{len(careers)}): ")

    if choice.isdigit() and 1 <= int(choice) <= len(careers):
        break

    print("Invalid choice! Please select a valid option.")


career = careers[int(choice) - 1]

print("\nSelected Career:", career)


# ==========================================
# 7. DISPLAY REQUIRED SKILLS
# ==========================================

print("\nRequired Skills for", career)

for skill, level in career_skills[career].items():

    if level == 1:
        level_name = "Beginner"

    elif level == 2:
        level_name = "Intermediate"

    else:
        level_name = "Advanced"

    print(skill, ":", level_name)


# ==========================================
# 8. COLLECT STUDENT SKILLS
# ==========================================

student_skills = {}

print("\nEnter Your Current Skill Levels")
print("1. Beginner")
print("2. Intermediate")
print("3. Advanced")


for skill in career_skills[career]:

    while True:

        try:
            level = int(input(f"Enter your {skill} level (1-3): "))

            if level in [1, 2, 3]:
                break

            print("Please enter 1, 2 or 3.")

        except ValueError:
            print("Invalid input! Please enter a number.")

    student_skills[skill] = level


# ==========================================
# 9. SKILL GAP ANALYSIS
# ==========================================

print("\n----- SKILL GAP ANALYSIS -----")

requirements_met = 0

for skill in career_skills[career]:

    required = career_skills[career][skill]
    current = student_skills[skill]

    result = calculate_gap(required, current)

    print(skill, "->", result)

    if current >= required:
        requirements_met += 1


# ==========================================
# 10. SKILL MATCH PERCENTAGE
# ==========================================

total_skills = len(career_skills[career])

percentage = (requirements_met / total_skills) * 100

print("\n----- SKILL MATCH SCORE -----")

print("Requirements Met:", requirements_met)
print("Total Skills:", total_skills)
print("Skill Match:", round(percentage, 2), "%")


# ==========================================
# 11. SKILL PRIORITY ANALYSIS
# ==========================================

skill_priorities = {}

print("\n----- SKILL PRIORITY -----")

for skill in career_skills[career]:

    required = career_skills[career][skill]
    current = student_skills[skill]

    priority = calculate_priority(required, current)

    skill_priorities[skill] = priority

    if priority != "Low":
        print(skill, "->", priority, "Priority")


# ==========================================
# 12. PRIORITY-WISE LEARNING SUGGESTIONS
# ==========================================

print("\n----- PRIORITY-WISE LEARNING SUGGESTIONS -----")

for priority in ["High", "Medium"]:

    print("\n", priority, "Priority:")

    found = False

    for skill, level in skill_priorities.items():

        if level == priority:

            print("\nImprove:", skill)

            suggestion = learning_suggestions.get(
                skill,
                "Explore learning resources and practice this skill."
            )

            print("Suggestion:", suggestion)

            found = True

    if not found:
        print("No skills in this category.")


# ==========================================
# 13. FINAL MESSAGE
# ==========================================

print("\n================================")
print("Thank you for using SkillPath AI!")
print("Keep learning and improving!")
print("================================")