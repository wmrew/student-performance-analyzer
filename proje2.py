
students = {
    101: {
        "name": "Ali",
        "grades": (70, 65, 80),
        "attendance": 0.85,
        "activities": ["python", "math", "ai"]
    },
    102: {
        "name": "Zeynep",
        "grades": (90, 95, 88),
        "attendance": 0.95,
        "activities": ["math", "statistics"]
    },
    103: {
        "name": "Mehmet",
        "grades": (40, 55, 60),
        "attendance": 0.60,
        "activities": ["python"]
    }
}


averages = {}
for student_id, info in students.items():

    avg = sum(info["grades"]) / len(info["grades"])

    averages[student_id] = round(avg, 1)

print(f"1. Ortalamalar: {averages}")


risky_students = set()
for student_id, info in students.items():

    if averages[student_id] < 60 or info["attendance"] < 0.70:
        risky_students.add(student_id)

print(f"2. Riskli Öğrenciler: {risky_students}")


all_activities = set()
activity_counts = {}

for info in students.values():
    for activity in info["activities"]:
        all_activities.add(activity)


        if activity in activity_counts:
            activity_counts[activity] += 1
        else:
            activity_counts[activity] = 1


shared_activities = set()
for activity, count in activity_counts.items():
    if count >= 2:
        shared_activities.add(activity)

print(f"3. Tüm Aktiviteler: {all_activities}")
print(f"   Ortak Aktiviteler (En az 2 kişi): {shared_activities}")


performance = {
    "high": [],
    "medium": [],
    "low": []
}

for student_id, avg in averages.items():
    if avg >= 85:
        performance["high"].append(student_id)
    elif avg >= 60:
        performance["medium"].append(student_id)
    else:
        performance["low"].append(student_id)

print(f"4. Başarı Performans Tablosu: {performance}")


error_students = []

for student_id, info in students.items():

    if len(info["grades"]) != 3:
        error_students.append(student_id)
    elif not (0 <= info["attendance"] <= 1):
        error_students.append(student_id)
    elif len(info["activities"]) == 0:
        error_students.append(student_id)

print(f"5. Hatalı Verisi Olan Öğrenciler: {error_students}")


best_student_id = None
max_avg = -1

for student_id, avg in averages.items():
    if avg > max_avg:
        max_avg = avg
        best_student_id = student_id


most_common_activity = ""
max_count = 0

for activity, count in activity_counts.items():
    if count > max_count:
        max_count = count
        most_common_activity = activity

print("\n" + "=" * 30)


print(f"ToplamÖğrenci:{len(students)}")
print(f"RiskliÖğrenciSayısı:{len(risky_students)}")
print(f"EnYaygınAktivite:{most_common_activity}")
print(f"EnBaşarılıÖğrenciID:{best_student_id}")