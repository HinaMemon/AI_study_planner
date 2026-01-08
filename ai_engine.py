from datetime import datetime, timedelta

def generate_timetable(subjects, exam_date):
    today = datetime.today().date()
    exam = datetime.strptime(exam_date, "%Y-%m-%d").date()
    total_days = (exam - today).days

    subject_tasks = []

    for name, strength, remaining in subjects:
        if strength == "weak":
            cover = remaining * 2
            revision = remaining
        else:
            cover = remaining
            revision = remaining // 2

        subject_tasks.append({
            "subject": name,
            "cover": cover,
            "revision": revision
        })

    daily_plan = []
    current_date = today

    for day in range(total_days):
        day_tasks = []

        for sub in subject_tasks:
            if sub["cover"] > 0:
                day_tasks.append({
                    "subject": sub["subject"],
                    "type": "Remaining Topics",
                    "hours": 1
                })
                sub["cover"] -= 1

            elif sub["revision"] > 0:
                day_tasks.append({
                    "subject": sub["subject"],
                    "type": "Revision",
                    "hours": 1
                })
                sub["revision"] -= 1

        daily_plan.append({
            "date": current_date.strftime("%d %b %Y"),
            "tasks": day_tasks
        })

        current_date += timedelta(days=1)

    return {
        "start_date": today.strftime("%d %b %Y"),
        "end_date": exam.strftime("%d %b %Y"),
        "daily_plan": daily_plan
    }
