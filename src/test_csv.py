import csv

with open("data/career_skills.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        career = row["Career"]
        skill = row["Skill"]
        level = int(row["Required_Level"])

        print("Career:", career)
        print("Skill:", skill)
        print("Required Level:", level)
        print("--------------------")