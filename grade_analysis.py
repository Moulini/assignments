if __name__ == "__main__":
    students = {"arun": [90, 50, 80], "bala": [40.50, 59.8, 80], "charu": [90, 95.6, 90.2]}
def process_scores(students):
    avg_score={}
    for scores in students:
        average=sum(students[scores])/len(students[scores])
        avg_score[scores]=round(average,2)
    return avg_score
print(process_scores(students))

averages=process_scores(students)
def classify_grades(averages):

    A_GRADE = 90
    B_GRADE = 75
    C_GRADE = 60


    results = {}
    for name, avg in averages.items():
        if avg >= A_GRADE:
            grade = "A"
        elif avg >= B_GRADE:
            grade = "B"
        elif avg >= C_GRADE:
            grade = "C"
        else:
            grade = "F"

        results[name] = (avg, grade)
    return results
final_grades = classify_grades(averages)
print("Final Grades:", final_grades)


def generate_report(classified, passing_avg=60):
    print("===== Student Grade Report =====")
    passed_count = 0
    total_students = len(classified)

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            passed_count += 1
        print(f"{name:<10} | Avg: {avg:<8} | Grade: {grade} | Status: {status}")

    print("=" * 32)
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {total_students - passed_count}")

    return passed_count

total_passed = generate_report(final_grades, passing_avg=60)
print(f"\nTotal students who passed: {total_passed}")


