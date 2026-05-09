def analyze_student(study, sleep, attendance):

    score = (study * 10) + (sleep * 5) + (attendance * 0.5)

    if score >= 120:
        return "Excellent Study Behaviour"
    elif score >= 90:
        return "Good Study Behaviour"
    else:
        return "Needs Improvement"