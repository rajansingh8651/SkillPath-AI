import csv
from pathlib import Path
from datetime import datetime
from student_guidance import show_student_guidance
from career_insights import show_career_insights
from student_needs_analysis import show_student_needs_insights

# ==========================================
# 1. FILE PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

CAREER_FILE = BASE_DIR / "data" / "career_skills.csv"
PROGRESS_FILE = BASE_DIR / "data" / "student_progress.csv"


# ==========================================
# 2. LOAD CAREER SKILLS
# ==========================================

def load_career_skills():

    career_skills = {}

    try:
        with open(CAREER_FILE, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            required_columns = ["Career", "Skill", "Required_Level"]

            if not reader.fieldnames or not all(
                column in reader.fieldnames for column in required_columns
            ):
                raise ValueError("Missing or incorrect CSV columns.")

            for row in reader:

                career = row["Career"].strip()
                skill = row["Skill"].strip()
                level = int(row["Required_Level"])

                if not career or not skill:
                    raise ValueError("Career or Skill name is empty.")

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


# ==========================================
# 3. LEARNING SUGGESTIONS
# ==========================================

learning_suggestions = {

    # Existing Career Skills

    "Python": "Learn functions, OOP and build Python projects.",

    "SQL": "Practice SELECT, JOIN, GROUP BY and subqueries.",

    "Git": "Learn Git commands and practice GitHub projects.",

    "DSA": "Practice arrays, strings, searching and sorting.",

    "Excel": "Learn formulas, charts and pivot tables.",

    "Statistics": "Study mean, median, probability and data analysis.",

    "HTML": "Learn HTML tags, forms and page structure.",

    "CSS": "Practice layouts, flexbox and responsive design.",

    "JavaScript": "Learn variables, functions, DOM and events.",


    # Software Developer Skills

    "Programming and Coding":
        "Practice Python programming, functions, OOP and small coding projects.",

    "Algorithms and Data Structures":
        "Learn arrays, strings, stacks, queues, searching and sorting algorithms.",

    "Requirements Analysis":
        "Practice identifying user requirements and writing simple SRS documents.",

    "Software Design":
        "Learn flowcharts, UML diagrams and basic software design principles.",

    "Unit Testing":
        "Learn Python unittest and write test cases for your programs.",

    "Debugging":
        "Practice finding errors using VS Code debugger and Python error messages.",

    "Data Management":
        "Learn SQL, database tables, CRUD operations and data organization."

}

# ==========================================
# 4. SKILL GAP AND PRIORITY FUNCTIONS
# ==========================================

def calculate_gap(required, current):

    if current < required:
        return "Needs Improvement"

    return "Requirement Met"


def calculate_priority(required, current):

    gap = required - current

    if gap >= 2:
        return "High"

    elif gap == 1:
        return "Medium"

    return "Low"


def get_level_name(level):

    levels = {
        1: "Beginner",
        2: "Intermediate",
        3: "Advanced"
    }

    return levels[level]


# ==========================================
# 5. LOAD PREVIOUS PROGRESS
# ==========================================

def load_progress_data():

    if not PROGRESS_FILE.exists():
        return []

    try:
        with open(PROGRESS_FILE, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            required_columns = [
                "Student_Name",
                "Career",
                "Assessment_Date",
                "Skill",
                "Current_Level"
            ]

            if not reader.fieldnames or not all(
                column in reader.fieldnames for column in required_columns
            ):
                print("Warning: Progress file has incorrect columns.")
                return []

            records = []

            for row in reader:

                level = int(row["Current_Level"])

                if level not in [1, 2, 3]:
                    continue

                records.append(row)

            return records

    except (ValueError, KeyError, csv.Error, OSError) as error:
        print("Warning: Unable to read previous progress.")
        print("Details:", error)
        return []


# ==========================================
# 6. SAVE STUDENT ASSESSMENT
# ==========================================

def save_assessment(student_name, career, student_skills):

    assessment_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file_exists = PROGRESS_FILE.exists() and PROGRESS_FILE.stat().st_size > 0

    try:
        with open(
            PROGRESS_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            fieldnames = [
                "Student_Name",
                "Career",
                "Assessment_Date",
                "Skill",
                "Current_Level"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if not file_exists:
                writer.writeheader()

            for skill, level in student_skills.items():

                writer.writerow({
                    "Student_Name": student_name,
                    "Career": career,
                    "Assessment_Date": assessment_date,
                    "Skill": skill,
                    "Current_Level": level
                })

        return assessment_date

    except OSError:
        print("Error: Unable to save student progress!")
        return None


# ==========================================
# 7. GET STUDENT ASSESSMENT HISTORY
# ==========================================

def get_student_history(records, student_name, career):

    history = {}

    for row in records:

        if (
            row["Student_Name"].strip().lower() == student_name.lower()
            and row["Career"] == career
        ):

            date = row["Assessment_Date"]

            if date not in history:
                history[date] = {}

            history[date][row["Skill"]] = int(row["Current_Level"])

    return history


# ==========================================
# 8. SELECT CAREER
# ==========================================

def select_career(career_skills):

    careers = list(career_skills.keys())

    print("\nSelect Your Career:")

    for index, career_name in enumerate(careers, start=1):
        print(f"{index}. {career_name}")

    while True:

        choice = input(f"Enter your choice (1-{len(careers)}): ")

        if choice.isdigit() and 1 <= int(choice) <= len(careers):
            return careers[int(choice) - 1]

        print("Invalid choice! Please select a valid option.")


# ==========================================
# 9. CALCULATE SKILL MATCH
# ==========================================

def calculate_match(required_skills, student_skills):

    requirements_met = 0

    for skill, required in required_skills.items():

        if student_skills.get(skill, 0) >= required:
            requirements_met += 1

    total_skills = len(required_skills)

    return (requirements_met / total_skills) * 100


# ==========================================
# 10. DISPLAY PROGRESS HISTORY
# ==========================================

def view_progress(history, required_skills):

    if not history:
        print("\nNo previous assessment found for this student and career.")
        print("Please complete a new assessment first.")
        return

    print("\n========== ASSESSMENT HISTORY ==========")

    dates = sorted(history.keys())

    for index, date in enumerate(dates, start=1):

        skills = history[date]

        percentage = calculate_match(required_skills, skills)

        print(f"\nAssessment {index}")
        print("Date:", date)
        print("Skill Match:", round(percentage, 2), "%")

    latest_date = dates[-1]
    latest_skills = history[latest_date]

    print("\n========== LATEST SKILL LEVELS ==========")

    for skill, level in latest_skills.items():

        print(skill, ":", get_level_name(level))


# ==========================================
# 11. MAIN PROGRAM
# ==========================================

def main():

    career_skills = load_career_skills()

    if not career_skills:
        print("Unable to start SkillPath AI.")
        return

    print("\n================================")
    print("          SkillPath AI")
    print("================================")

    print("Welcome to SkillPath AI!")

    print("\n1. New Skill Assessment")
    print("2. View Previous Progress")

    while True:

        option = input("\nEnter your choice (1 or 2): ")

        if option in ["1", "2"]:
            break

        print("Invalid choice! Please enter 1 or 2.")

    student_name = input("\nEnter your name: ").strip()

    while not student_name:
        print("Name cannot be empty!")
        student_name = input("Enter your name: ").strip()

    career = select_career(career_skills)

    print("\nSelected Career:", career)

    records = load_progress_data()

    history = get_student_history(records, student_name, career)

    required_skills = career_skills[career]

    # ======================================
    # OPTION 1: NEW ASSESSMENT
    # ======================================

    if option == "1":

        previous_skills = None

        if history:
            previous_date = sorted(history.keys())[-1]
            previous_skills = history[previous_date]

        print("\nRequired Skills for", career)

        for skill, level in required_skills.items():
            print(skill, ":", get_level_name(level))

        print("\nEnter Your Current Skill Levels")
        print("1. Beginner")
        print("2. Intermediate")
        print("3. Advanced")

        student_skills = {}

        for skill in required_skills:

            while True:

                try:
                    level = int(input(f"Enter your {skill} level (1-3): "))

                    if level in [1, 2, 3]:
                        break

                    print("Please enter 1, 2 or 3.")

                except ValueError:
                    print("Invalid input! Please enter a number.")

            student_skills[skill] = level

        # Skill Gap Analysis

        print("\n========== SKILL GAP ANALYSIS ==========")

        for skill, required in required_skills.items():

            current = student_skills[skill]

            result = calculate_gap(required, current)

            print(skill, "->", result)

        # Skill Match

        percentage = calculate_match(required_skills, student_skills)

        print("\n========== SKILL MATCH SCORE ==========")

        print("Skill Match:", round(percentage, 2), "%")

        # Priority Analysis

        skill_priorities = {}

        print("\n========== SKILL PRIORITY ==========")

        for skill, required in required_skills.items():

            current = student_skills[skill]

            priority = calculate_priority(required, current)

            skill_priorities[skill] = priority

            if priority != "Low":
                print(skill, "->", priority, "Priority")

        # Learning Suggestions

        print("\n========== LEARNING SUGGESTIONS ==========")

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

        # Compare Previous Assessment

        if previous_skills:

            print("\n========== YOUR PROGRESS ==========")

            for skill, current in student_skills.items():

                previous = previous_skills.get(skill)

                if previous is None:
                    continue

                if current > previous:
                    status = "Improved"

                elif current == previous:
                    status = "No Change"

                else:
                    status = "Level Decreased"

                print(
                    skill,
                    ":",
                    get_level_name(previous),
                    "->",
                    get_level_name(current),
                    "|",
                    status
                )

            old_score = calculate_match(required_skills, previous_skills)

            print("\nPrevious Match:", round(old_score, 2), "%")
            print("Current Match:", round(percentage, 2), "%")

            difference = percentage - old_score

            if difference > 0:
                print("Overall Improvement:", round(difference, 2), "%")

            elif difference < 0:
                print("Overall Change:", round(difference, 2), "%")

            else:
                print("Overall Match Score: No Change")

        else:
            print("\nThis is your first assessment!")
            print("Complete another assessment later to track improvement.")

        # Save Progress

        saved_date = save_assessment(
            student_name,
            career,
            student_skills
        )

        if saved_date:
            print("\nYour assessment has been saved successfully!")
            print("Assessment Date:", saved_date)


        # Student-Specific Career Guidance
        show_student_guidance(student_skills, skill_priorities)

        # Career-Specific Dataset Insights
        show_career_insights(career)

        show_student_needs_insights()

    # ======================================
    # OPTION 2: VIEW PREVIOUS PROGRESS
    # ======================================

    else:

        view_progress(history, required_skills)

    print("\n================================")
    print("Thank you for using SkillPath AI!")
    print("Keep learning and improving!")
    print("================================")


if __name__ == "__main__":
    main()
