
# SkillPath AI
# Student Skill Gap Analysis and Career Guidance System


# 1. Welcome Message

print("================================")
print("          SkillPath AI")
print("================================")

print("Welcome to SkillPath AI!")
print("Your journey towards your career starts here.")


# 2. Career Selection

print("\nSelect Your Career:")
print("1. Python Developer")
print("2. Data Analyst")
print("3. Web Developer")

while True:
    choice = input("Enter your choice (1-3): ")

    if choice in ["1", "2", "3"]:
        break
    else:
        print("Invalid choice! Please select 1, 2 or 3.")


# 3. Identify Selected Career

if choice == "1":
    career = "Python Developer"
elif choice == "2":
    career = "Data Analyst"
else:
    career = "Web Developer"

print("\nSelected Career:", career)


# 4. Required Skills

career_skills = {
    "Python Developer": {
        "Python": 3,
        "SQL": 2,
        "Git": 2,
        "DSA": 2
    },
    "Data Analyst": {
        "Python": 2,
        "SQL": 3,
        "Excel": 3,
        "Statistics": 2
    },
    "Web Developer": {
        "HTML": 3,
        "CSS": 3,
        "JavaScript": 3,
        "Git": 2
    }
}


# 5. Learning Suggestions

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


# 6. Skill Gap Calculation Function

def calculate_gap(required, current):

    if current < required:
        return "Needs Improvement"
    else:
        return "Requirement Met"


# 7. Skill Priority Function

def calculate_priority(required, current):

    gap = required - current

    if gap == 2:
        return "High"
    elif gap == 1:
        return "Medium"
    else:
        return "Low"


# 8. Display Required Skills

print("\nRequired Skills for", career)

for skill, level in career_skills[career].items():

    if level == 1:
        level_name = "Beginner"
    elif level == 2:
        level_name = "Intermediate"
    else:
        level_name = "Advanced"

    print(skill, ":", level_name)


# 9. Collect Student Skills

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
            else:
                print("Please enter 1, 2 or 3.")

        except ValueError:
            print("Invalid input! Please enter a number.")

    student_skills[skill] = level


# 10. Skill Gap Analysis

print("\n----- SKILL GAP ANALYSIS -----")

requirements_met = 0

for skill in career_skills[career]:

    required = career_skills[career][skill]
    current = student_skills[skill]

    result = calculate_gap(required, current)

    print(skill, "->", result)

    if current >= required:
        requirements_met += 1


# 11. Skill Match Percentage

total_skills = len(career_skills[career])

percentage = (requirements_met / total_skills) * 100

print("\n----- SKILL MATCH SCORE -----")
print("Requirements Met:", requirements_met)
print("Total Skills:", total_skills)
print("Skill Match:", round(percentage, 2), "%")


# 12. Skill Priority Analysis

skill_priorities = {}

print("\n----- SKILL PRIORITY -----")

for skill in career_skills[career]:

    required = career_skills[career][skill]
    current = student_skills[skill]

    priority = calculate_priority(required, current)

    skill_priorities[skill] = priority

    if priority != "Low":
        print(skill, "->", priority, "Priority")


# 13. Priority-wise Learning Suggestions

print("\n----- PRIORITY-WISE LEARNING SUGGESTIONS -----")

for priority in ["High", "Medium"]:

    print("\n", priority, "Priority:")

    found = False

    for skill, level in skill_priorities.items():

        if level == priority:

            print("\nImprove:", skill)
            print("Suggestion:", learning_suggestions[skill])

            found = True

    if not found:
        print("No skills in this category.")
