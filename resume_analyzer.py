import re

skills = ["python", "java", "machine learning", "data science", "sql", "html", "css", "javascript", "ai"]

def analyze_resume(text):
    text = text.lower()
    found = []

    for skill in skills:
        if skill in text:
            found.append(skill)

    score = (len(found) / len(skills)) * 100

    print("\nDetected Skills:")
    for s in found:
        print("-", s)

    print("\nResume Score:", round(score, 2), "%")

    if score < 40:
        print("Suggestion: Add more technical skills and project experience.")
    elif score < 70:
        print("Suggestion: Improve by adding internships or certifications.")
    else:
        print("Great resume!")

resume = input("Paste your resume text here:\n")
analyze_resume(resume)
