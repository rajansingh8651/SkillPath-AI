
# ==========================================
# SKILLPATH AI - STUDENT-SPECIFIC GUIDANCE
# ==========================================

def show_student_guidance(student_skills, skill_priorities):

    print("\n" + "=" * 55)
    print("       PERSONALIZED CAREER GUIDANCE")
    print("=" * 55)

    guidance_rules = {

        "Programming and Coding": (
            "Build small Python projects and practice programming daily."
        ),

        "Algorithms and Data Structures": (
            "Practice arrays, strings, searching and sorting algorithms."
        ),

        "Requirements Analysis": (
            "Learn requirement gathering and practice writing SRS documents."
        ),

        "Software Design": (
            "Practice flowcharts, UML diagrams and software design."
        ),

        "Unit Testing": (
            "Write test cases using Python unittest."
        ),

        "Debugging": (
            "Use VS Code debugger to find and fix programming errors."
        ),

        "Data Management": (
            "Practice SQL queries and database CRUD operations."
        ),

        "Python": (
            "Practice Python functions, OOP and small projects."
        ),

        "SQL": (
            "Practice SQL SELECT, JOIN and GROUP BY queries."
        ),

        "Git": (
            "Practice Git commands and upload projects to GitHub."
        ),

        "DSA": (
            "Practice arrays, strings, searching and sorting."
        ),

        "HTML": (
            "Build simple web pages using HTML."
        ),

        "CSS": (
            "Practice CSS layouts and responsive web design."
        ),

        "JavaScript": (
            "Practice JavaScript functions, DOM and events."
        )
    }

    found = False

    print("\nYour Skills Needing Improvement:\n")

    for skill, priority in skill_priorities.items():

        if priority in ["High", "Medium"]:

            found = True

            current_level = student_skills[skill]

            print("Skill:", skill)
            level_names = {
                1: "Beginner",
                2: "Intermediate",
                3: "Advanced"
            }
            print("Current Level:", level_names[current_level])
            print("Priority:", priority)

            suggestion = guidance_rules.get(
                skill,
                "Explore learning resources and practice this skill."
            )

            print("Recommended Action:", suggestion)
            print("-" * 55)

    if not found:

        print("Excellent! All required skill levels are met.")

        print("Continue practicing to maintain your skills.")

    print("\nAdditional Career Development Tips:")

    print("1. Build practical projects.")
    print("2. Prepare and improve your resume.")
    print("3. Practice mock interviews.")
    print("4. Connect with experienced professionals.")

    print("\n" + "=" * 55)
